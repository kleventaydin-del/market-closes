"""
Monthly market data pull for the thematic equity reports.

Reads tickers.csv (columns: ticker, name, theme, subsegment), pulls data from
Yahoo Finance via yfinance, computes fundamentals, valuation, revisions and risk
metrics, and writes:
  output/market_data_YYYY-MM-DD.xlsx   (dated file)
  output/market_data_latest.xlsx       (same content, fixed name for the report)
  output/summary_latest.csv            (summary sheet as CSV)
  logs/pull_YYYY-MM-DD.log

yfinance is unofficial and Yahoo changes its pages from time to time. Every
section is wrapped so one failure never stops the run; failures are listed on
the data_quality sheet. Figures are as published by Yahoo and are not audited.
"""

import datetime as dt
import logging
import math
import os
import sys
import time
import traceback

import numpy as np
import pandas as pd

try:
    import yfinance as yf
except ImportError:
    sys.exit("yfinance is not installed. Run setup.bat first.")

HERE = os.path.dirname(os.path.abspath(__file__))
# GitHub version: outputs and logs are written next to this script (the repo's monthly/ folder)
OUT_DIR = HERE
LOG_DIR = os.path.join(HERE, "logs")
os.makedirs(OUT_DIR, exist_ok=True)
os.makedirs(LOG_DIR, exist_ok=True)

TODAY = dt.date.today().isoformat()
logging.basicConfig(
    filename=os.path.join(LOG_DIR, f"pull_{TODAY}.log"),
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)
log = logging.getLogger("pull")
console = logging.StreamHandler(sys.stdout)
console.setLevel(logging.INFO)
log.addHandler(console)

BENCHMARK = "QQQ"
PAUSE_SECONDS = 2.0  # be gentle with Yahoo (cloud servers are throttled more than home connections)


# ---------------------------------------------------------------- helpers

def safe(fn, default=None):
    try:
        return fn()
    except Exception:
        return default


def num(x):
    try:
        if x is None:
            return np.nan
        v = float(x)
        return v if math.isfinite(v) else np.nan
    except Exception:
        return np.nan


def pick_row(df, names):
    """First matching row of a yfinance statement (columns = periods, newest first)."""
    if df is None or not isinstance(df, pd.DataFrame) or df.empty:
        return None
    for n in names:
        if n in df.index:
            return df.loc[n]
    return None


def latest(series, i=0):
    if series is None:
        return np.nan
    vals = [num(v) for v in series.values]
    vals = [v for v in vals if not math.isnan(v)]
    return vals[i] if len(vals) > i else np.nan


def ttm(qdf, names):
    """Sum of the last four quarters, if four are available."""
    row = pick_row(qdf, names)
    if row is None:
        return np.nan
    vals = [num(v) for v in row.values[:4]]
    if len(vals) < 4 or any(math.isnan(v) for v in vals):
        return np.nan
    return sum(vals)


def ratio(a, b):
    a, b = num(a), num(b)
    if math.isnan(a) or math.isnan(b) or b == 0:
        return np.nan
    return a / b


def fx_to_usd(currency, cache):
    """USD value of one unit of `currency`. GBp (pence) handled."""
    if not currency or currency == "USD":
        return 1.0
    if currency in cache:
        return cache[currency]
    scale = 1.0
    cur = currency
    if currency in ("GBp", "GBX"):
        cur, scale = "GBP", 0.01
    rate = np.nan
    hist = safe(lambda: yf.Ticker(f"{cur}USD=X").history(period="5d"))
    if hist is not None and not hist.empty:
        rate = num(hist["Close"].dropna().iloc[-1]) * scale
    cache[currency] = rate
    return rate


def est_value(df, period, col="avg"):
    if df is None or not isinstance(df, pd.DataFrame) or df.empty:
        return np.nan
    if period in df.index and col in df.columns:
        return num(df.loc[period, col])
    return np.nan


# ---------------------------------------------------------------- per ticker

def pull_one(sym, meta, fx_cache, issues):
    t = yf.Ticker(sym)
    rec = {"ticker": sym, **meta}

    def note(section, msg):
        issues.append({"ticker": sym, "section": section, "issue": msg})

    info = safe(lambda: t.info, {}) or {}
    for wait in (10, 30):  # retry: Yahoo often refuses a first request from cloud servers
        if info:
            break
        time.sleep(wait)
        info = safe(lambda: t.info, {}) or {}
    if not info:
        note("info", "no info returned")

    is_fund = str(info.get("quoteType", "")).upper() in ("ETF", "MUTUALFUND", "INDEX")
    rec["is_fund"] = is_fund
    currency = info.get("currency") or safe(lambda: t.fast_info["currency"])
    fin_currency = info.get("financialCurrency") or currency
    rec["currency"] = currency
    rec["financial_currency"] = fin_currency
    rec["currency_mismatch"] = bool(currency and fin_currency and currency != fin_currency
                                    and not (currency == "GBp" and fin_currency == "GBP"))
    if rec["currency_mismatch"]:
        note("currency", f"price in {currency}, financials in {fin_currency}: computed multiples may be off; prefer Yahoo's own ratios")

    # ---- prices and risk
    hist = safe(lambda: t.history(period="5y", auto_adjust=True))
    closes = None
    if hist is None or hist.empty:
        note("prices", "no price history")
    else:
        closes = hist["Close"].dropna()
        closes.index = closes.index.tz_localize(None) if closes.index.tz is not None else closes.index
        px = closes.iloc[-1]
        rec["price"] = num(px)
        rec["price_date"] = closes.index[-1].date().isoformat()
        for label, days in (("ret_1m", 21), ("ret_3m", 63), ("ret_6m", 126), ("ret_12m", 252)):
            rec[label] = ratio(px, closes.iloc[-days - 1]) - 1 if len(closes) > days else np.nan
        last_year = closes.iloc[-252:]
        daily = last_year.pct_change().dropna()
        rec["vol_1y"] = num(daily.std() * math.sqrt(252)) if len(daily) > 50 else np.nan
        dd = last_year / last_year.cummax() - 1
        rec["max_drawdown_1y"] = num(dd.min())
        rec["from_52w_high"] = ratio(px, last_year.max()) - 1
        rec["vs_200d_ma"] = ratio(px, closes.iloc[-200:].mean()) - 1 if len(closes) >= 200 else np.nan
        vol = hist["Volume"].iloc[-63:]
        rec["avg_daily_value_3m_local"] = num((vol * hist["Close"].iloc[-63:]).mean())

    # Prices of London stocks are quoted in pence (GBp); market cap and accounts are in pounds.
    pence = currency in ("GBp", "GBX")
    price_major = rec.get("price", np.nan) / 100 if pence else rec.get("price", np.nan)
    major_ccy = "GBP" if pence else currency
    fx = fx_to_usd(currency, fx_cache)            # one unit of the quoted price -> USD
    fx_major = fx_to_usd(major_ccy, fx_cache)     # one unit of the main currency -> USD
    fx_fin = fx_to_usd(fin_currency if fin_currency not in ("GBp", "GBX") else "GBP", fx_cache)
    to_major = ratio(fx_fin, fx_major)            # converts accounts currency into the main currency
    rec["fx_to_usd"] = fx_major
    rec["fin_to_price_ccy"] = to_major

    if is_fund:
        rec["market_cap_usd"] = np.nan
        rec["avg_daily_value_3m_usd"] = rec.get("avg_daily_value_3m_local", np.nan) * fx
        return rec, closes, [], []

    # ---- size (Yahoo reports market cap and EV in the main currency)
    mcap = num(info.get("marketCap"))
    ev = num(info.get("enterpriseValue"))
    rec["market_cap_usd"] = mcap * fx_major if not math.isnan(mcap) else np.nan
    rec["enterprise_value_usd"] = ev * fx_major if not math.isnan(ev) else np.nan
    rec["avg_daily_value_3m_usd"] = rec.get("avg_daily_value_3m_local", np.nan) * fx

    # ---- statements
    inc_a = safe(lambda: t.income_stmt)
    inc_q = safe(lambda: t.quarterly_income_stmt)
    cf_a = safe(lambda: t.cashflow)
    cf_q = safe(lambda: t.quarterly_cashflow)
    bs_q = safe(lambda: t.quarterly_balance_sheet)
    bs_a = safe(lambda: t.balance_sheet)
    for name, df in (("income_stmt", inc_a), ("cashflow", cf_a), ("balance_sheet", bs_a)):
        if df is None or (isinstance(df, pd.DataFrame) and df.empty):
            note(name, "missing")

    rev_ttm = ttm(inc_q, ["Total Revenue", "Operating Revenue"])
    if math.isnan(rev_ttm):
        rev_ttm = latest(pick_row(inc_a, ["Total Revenue", "Operating Revenue"]))
    gp_ttm = ttm(inc_q, ["Gross Profit"])
    ebit_ttm = ttm(inc_q, ["EBIT", "Operating Income"])
    ebitda_ttm = ttm(inc_q, ["EBITDA", "Normalized EBITDA"])
    ocf_ttm = ttm(cf_q, ["Operating Cash Flow"])
    capex_ttm = ttm(cf_q, ["Capital Expenditure"])
    fcf_ttm = ttm(cf_q, ["Free Cash Flow"])
    if math.isnan(fcf_ttm) and not math.isnan(ocf_ttm) and not math.isnan(capex_ttm):
        fcf_ttm = ocf_ttm + capex_ttm  # capex is negative in Yahoo data
    sbc_ttm = ttm(cf_q, ["Stock Based Compensation"])

    rec["revenue_ttm_fin_ccy"] = rev_ttm
    rec["gross_margin_ttm"] = ratio(gp_ttm, rev_ttm)
    rec["ebit_margin_ttm"] = ratio(ebit_ttm, rev_ttm)
    rec["ebitda_margin_ttm"] = ratio(ebitda_ttm, rev_ttm)
    rec["fcf_margin_ttm"] = ratio(fcf_ttm, rev_ttm)
    rec["sbc_pct_revenue_ttm"] = ratio(sbc_ttm, rev_ttm)
    fcf_ex_sbc = fcf_ttm - sbc_ttm if not math.isnan(sbc_ttm) else np.nan
    rec["fcf_ex_sbc_margin_ttm"] = ratio(fcf_ex_sbc, rev_ttm)

    debt = latest(pick_row(bs_q, ["Total Debt"]))
    cash = latest(pick_row(bs_q, ["Cash Cash Equivalents And Short Term Investments",
                                  "Cash And Cash Equivalents"]))
    if math.isnan(debt) and not math.isnan(cash):
        debt = 0.0
    net_debt = debt - cash if not (math.isnan(debt) or math.isnan(cash)) else np.nan
    rec["net_debt_fin_ccy"] = net_debt
    rec["net_debt_to_ebitda"] = ratio(net_debt, ebitda_ttm)
    # Own enterprise value in the main currency: Yahoo's EV is unreliable for ADRs and mixed currencies
    ev_yahoo = ev
    if not math.isnan(mcap) and not math.isnan(net_debt) and not math.isnan(to_major):
        ev = mcap + net_debt * to_major
    rec["enterprise_value_usd"] = ev * fx_major if not math.isnan(ev) else np.nan
    if not math.isnan(ev_yahoo) and not math.isnan(ev) and ev > 0 and abs(ev_yahoo / ev - 1) > 0.5:
        note("valuation", "Yahoo enterprise value differs from own calculation by more than 50%; own figure used")

    shares_row = pick_row(bs_q, ["Ordinary Shares Number", "Share Issued"])
    if shares_row is not None:
        s = [num(v) for v in shares_row.values]
        s = [v for v in s if not math.isnan(v)]
        rec["share_count_change_1y"] = (s[0] / s[4] - 1) if len(s) >= 5 and s[4] else np.nan
    else:
        rec["share_count_change_1y"] = np.nan

    # ROIC approximation: EBIT x (1 - 21%) / (debt + equity - cash)
    equity = latest(pick_row(bs_q, ["Stockholders Equity", "Common Stock Equity"]))
    invested = (debt if not math.isnan(debt) else 0) + equity - (cash if not math.isnan(cash) else 0)
    rec["roic_approx"] = ratio(ebit_ttm * 0.79, invested) if not math.isnan(equity) and invested > 0 else np.nan

    # ---- estimates and revisions
    ee = safe(lambda: t.earnings_estimate)
    re_ = safe(lambda: t.revenue_estimate)
    trend = safe(lambda: t.eps_trend)
    revs = safe(lambda: t.eps_revisions)
    if ee is None or (isinstance(ee, pd.DataFrame) and ee.empty):
        note("estimates", "no earnings estimates")

    eps_fy0 = est_value(ee, "0y", "yearAgoEps")
    eps_fy1 = est_value(ee, "0y")
    eps_fy2 = est_value(ee, "+1y")
    rev_fy1 = est_value(re_, "0y")
    rev_fy2 = est_value(re_, "+1y")
    rev_fy0 = est_value(re_, "0y", "yearAgoRevenue")
    rec.update({
        "eps_fy0": eps_fy0, "eps_fy1": eps_fy1, "eps_fy2": eps_fy2,
        "eps_growth_fy1": ratio(eps_fy1, eps_fy0) - 1 if eps_fy0 and eps_fy0 > 0 else np.nan,
        "eps_growth_fy2": ratio(eps_fy2, eps_fy1) - 1 if eps_fy1 and eps_fy1 > 0 else np.nan,
        "rev_fy1": rev_fy1, "rev_fy2": rev_fy2,
        "rev_growth_fy1": ratio(rev_fy1, rev_fy0) - 1,
        "rev_growth_fy2": ratio(rev_fy2, rev_fy1) - 1,
        "analysts_fy1": est_value(ee, "0y", "numberOfAnalysts"),
    })
    if eps_fy0 and eps_fy0 > 0 and eps_fy2 and eps_fy2 > 0:
        rec["eps_cagr_fy0_fy2"] = (eps_fy2 / eps_fy0) ** 0.5 - 1
    else:
        rec["eps_cagr_fy0_fy2"] = np.nan
    rec["eps_fy3"] = np.nan  # not available from Yahoo; filled from other sources by the report
    rec["note_fy3"] = "FY3 not in Yahoo data"

    for period, tag in (("0y", "fy1"), ("+1y", "fy2")):
        cur = est_value(trend, period, "current")
        d30 = est_value(trend, period, "30daysAgo")
        d90 = est_value(trend, period, "90daysAgo")
        rec[f"eps_rev_30d_{tag}"] = ratio(cur, d30) - 1
        rec[f"eps_rev_90d_{tag}"] = ratio(cur, d90) - 1
    up = est_value(revs, "+1y", "upLast30days")
    down = est_value(revs, "+1y", "downLast30days")
    rec["revisions_up_30d_fy2"] = up
    rec["revisions_down_30d_fy2"] = down

    # ---- valuation
    px = price_major
    rec["pe_fy1"] = ratio(px, eps_fy1) if eps_fy1 and eps_fy1 > 0 else np.nan
    rec["pe_fy2"] = ratio(px, eps_fy2) if eps_fy2 and eps_fy2 > 0 else np.nan
    rec["pe_trailing_yahoo"] = num(info.get("trailingPE"))
    rec["pe_forward_yahoo"] = num(info.get("forwardPE"))
    # Per-share estimates for ADRs and cross-listings can be in either currency; check against Yahoo
    # Yahoo's forwardPE uses next fiscal year (FY2). For mixed-currency listings, per-share estimates
    # can be in either currency: keep whichever version agrees with Yahoo.
    if rec["currency_mismatch"] and not math.isnan(rec["pe_fy2"]) and not math.isnan(rec["pe_forward_yahoo"]):
        alt2 = ratio(px, eps_fy2 * to_major)
        if abs(alt2 / rec["pe_forward_yahoo"] - 1) < abs(rec["pe_fy2"] / rec["pe_forward_yahoo"] - 1):
            rec["pe_fy2"] = alt2
            rec["pe_fy1"] = ratio(px, eps_fy1 * to_major) if eps_fy1 and eps_fy1 > 0 else np.nan
    if not math.isnan(rec["pe_fy2"]) and not math.isnan(rec["pe_forward_yahoo"]) and rec["pe_forward_yahoo"] > 0:
        gap = rec["pe_fy2"] / rec["pe_forward_yahoo"] - 1
        rec["pe_check_vs_yahoo"] = gap
        if abs(gap) > 0.3:
            note("valuation", f"computed P/E FY2 {rec['pe_fy2']:.1f} differs from Yahoo forward P/E {rec['pe_forward_yahoo']:.1f}; check (one-offs, adjusted vs reported, or fiscal-year timing)")
    rec["peg_fy2"] = (rec["pe_fy2"] / (rec["eps_cagr_fy0_fy2"] * 100)
                      if rec["eps_cagr_fy0_fy2"] and rec["eps_cagr_fy0_fy2"] > 0 else np.nan)
    # Revenue estimates are usually in the accounts currency, but not always (e.g. some Istanbul
    # listings). Decide by comparing with trailing revenue, which is in the accounts currency.
    rev_factor = to_major
    r_ratio = ratio(rev_fy1, rev_ttm)
    if rec["currency_mismatch"] and not math.isnan(r_ratio) and not (0.33 < r_ratio < 3):
        rev_factor = 1.0
        note("currency", "revenue estimates appear to be in the price currency, not the accounts currency")
    rec["ev_sales_fy1"] = ratio(ev, rev_fy1 * rev_factor)
    rec["ev_sales_fy2"] = ratio(ev, rev_fy2 * rev_factor)
    ev_rev_yahoo = num(info.get("enterpriseToRevenue"))
    rec["ev_sales_trailing_yahoo"] = ev_rev_yahoo
    rec["ev_ebitda_trailing_yahoo"] = num(info.get("enterpriseToEbitda"))
    rec["fcf_yield_ttm"] = ratio(fcf_ttm * to_major, mcap)
    rec["fcf_ex_sbc_yield_ttm"] = ratio(fcf_ex_sbc * to_major, mcap)
    rec["price_to_book"] = num(info.get("priceToBook"))
    rec["dividend_yield"] = num(info.get("dividendYield"))

    # Coarse trailing P/E history from annual EPS and year-end prices (up to 4 points)
    eps_a = pick_row(inc_a, ["Diluted EPS", "Basic EPS"])
    pe_hist = []
    if eps_a is not None and closes is not None:
        for period, e in eps_a.items():
            e = num(e)
            if math.isnan(e) or e <= 0:
                continue
            p = closes[closes.index <= pd.Timestamp(period)]
            if len(p):
                pe_hist.append((num(p.iloc[-1]) / (100 if pence else 1)) / (e * to_major))
    rec["pe_history_points"] = len(pe_hist)
    cur_pe = rec["pe_trailing_yahoo"]
    rec["pe_trailing_vs_history_pct"] = (
        float(np.mean([h <= cur_pe for h in pe_hist])) if pe_hist and not math.isnan(cur_pe) else np.nan)

    # ---- positioning and calendar
    rec["short_pct_float"] = num(info.get("shortPercentOfFloat"))
    rec["short_ratio_days"] = num(info.get("shortRatio"))
    rec["insiders_pct"] = num(info.get("heldPercentInsiders"))
    rec["institutions_pct"] = num(info.get("heldPercentInstitutions"))
    cal = safe(lambda: t.calendar, {}) or {}
    ed = cal.get("Earnings Date") if isinstance(cal, dict) else None
    rec["next_earnings"] = str(ed[0]) if isinstance(ed, (list, tuple)) and ed else (str(ed) if ed else "")
    ins = safe(lambda: t.insider_transactions)
    if isinstance(ins, pd.DataFrame) and not ins.empty and "Text" in ins.columns:
        recent = ins.head(20)
        rec["insider_buys_recent"] = int(recent["Text"].astype(str).str.contains("Purchase", case=False).sum())
        rec["insider_sales_recent"] = int(recent["Text"].astype(str).str.contains("Sale", case=False).sum())

    # ---- implied move from the first option expiry after the next earnings date
    rec["implied_move_next_earnings"] = np.nan
    expiries = safe(lambda: t.options, ()) or ()
    if expiries and rec["next_earnings"] and not math.isnan(px):
        try:
            edate = pd.Timestamp(rec["next_earnings"][:10])
            today = pd.Timestamp(TODAY)
            after = [e for e in expiries if pd.Timestamp(e) >= edate]
            if edate >= today and (edate - today).days <= 60 and after:
                chain = t.option_chain(after[0])
                calls, puts = chain.calls, chain.puts
                k = calls.iloc[(calls["strike"] - px).abs().argsort()[:1]]["strike"].iloc[0]
                c = calls.loc[calls["strike"] == k, "lastPrice"].iloc[0]
                p = puts.loc[puts["strike"] == k, "lastPrice"].iloc[0]
                rec["implied_move_next_earnings"] = num((c + p) / rec["price"])
        except Exception:
            note("options", "implied move not computed")

    statements = []
    for kind, df in (("income_annual", inc_a), ("cashflow_annual", cf_a), ("balance_annual", bs_a),
                     ("income_quarterly", inc_q), ("cashflow_quarterly", cf_q), ("balance_quarterly", bs_q)):
        if isinstance(df, pd.DataFrame) and not df.empty:
            rows = []
            for item in df.index:
                for period in df.columns:
                    rows.append({"item": str(item),
                                 "period": str(getattr(period, "date", lambda: period)()),
                                 "value": num(df.loc[item, period])})
            long = pd.DataFrame(rows)
            long.insert(0, "statement", kind)
            long.insert(0, "ticker", sym)
            statements.append(long)

    est_frames = []
    for kind, df in (("earnings_estimate", ee), ("revenue_estimate", re_), ("eps_trend", trend), ("eps_revisions", revs)):
        if isinstance(df, pd.DataFrame) and not df.empty:
            d = df.reset_index().rename(columns={"index": "period"})
            d.insert(0, "table", kind)
            d.insert(0, "ticker", sym)
            est_frames.append(d)

    return rec, closes, statements, est_frames


# ---------------------------------------------------------------- main

def main():
    tick_path = os.path.join(HERE, "tickers.csv")
    tickers = pd.read_csv(tick_path, dtype=str).fillna("")
    if BENCHMARK not in set(tickers["ticker"]):
        tickers = pd.concat([pd.DataFrame([{"ticker": BENCHMARK, "name": "Invesco QQQ", "theme": "Benchmark",
                                            "subsegment": ""}]), tickers], ignore_index=True)

    records, price_cols, statements, estimates, issues = [], {}, [], [], []
    fx_cache = {}
    for _, row in tickers.iterrows():
        sym = row["ticker"].strip()
        if not sym:
            continue
        meta = {k: row.get(k, "") for k in ("name", "theme", "subsegment")}
        log.info("Pulling %s", sym)
        try:
            rec, closes, st, est = pull_one(sym, meta, fx_cache, issues)
            records.append(rec)
            if closes is not None:
                price_cols[sym] = closes
            statements.extend(st)
            estimates.extend(est)
        except Exception as e:
            issues.append({"ticker": sym, "section": "all", "issue": f"failed: {e}"})
            log.error("Failed %s\n%s", sym, traceback.format_exc())
        time.sleep(PAUSE_SECONDS)

    summary = pd.DataFrame(records)
    prices = pd.DataFrame(price_cols).sort_index()

    # Correlations over the last year: with QQQ and with the AI basket (theme contains "AI")
    if not prices.empty and BENCHMARK in prices:
        rets = prices.iloc[-260:].pct_change().dropna(how="all")
        ai_cols = [r["ticker"] for r in records if "AI" in str(r.get("theme", "")) and r["ticker"] in rets]
        ai_basket = rets[ai_cols].mean(axis=1) if ai_cols else None
        corr_qqq, corr_ai = {}, {}
        for c in rets.columns:
            corr_qqq[c] = num(rets[c].corr(rets[BENCHMARK]))
            corr_ai[c] = num(rets[c].corr(ai_basket)) if ai_basket is not None else np.nan
        summary["corr_qqq_1y"] = summary["ticker"].map(corr_qqq)
        summary["corr_ai_basket_1y"] = summary["ticker"].map(corr_ai)
        summary["beta_qqq_1y"] = summary["ticker"].map(
            {c: num(rets[c].cov(rets[BENCHMARK]) / rets[BENCHMARK].var()) for c in rets.columns})
        corr_matrix = rets.corr()
    else:
        corr_matrix = pd.DataFrame()

    # Data quality: count of missing key fields per ticker
    key_fields = ["price", "market_cap_usd", "rev_growth_fy1", "eps_fy1", "eps_fy2", "pe_fy2",
                  "gross_margin_ttm", "fcf_margin_ttm", "net_debt_to_ebitda", "vol_1y", "eps_rev_90d_fy2"]
    if not summary.empty:
        present = [f for f in key_fields if f in summary]
        summary["missing_key_fields"] = summary[present].isna().sum(axis=1)
        summary.insert(0, "pulled_on", TODAY)

    quality = pd.DataFrame(issues) if issues else pd.DataFrame(columns=["ticker", "section", "issue"])
    readme = pd.DataFrame({
        "item": ["pulled_on", "source", "fy1 / fy2", "fy3", "multiples", "returns", "currency",
                 "pe_trailing_vs_history_pct", "roic_approx", "caveat"],
        "note": [TODAY, "Yahoo Finance via yfinance (unofficial)",
                 "Current and next fiscal year consensus (Yahoo periods 0y and +1y)",
                 "Not available from Yahoo; the report fills it from other sources or marks it",
                 "Computed from price and consensus; Yahoo's own ratios kept alongside for checking",
                 "Total return using adjusted prices",
                 "Market cap, EV and trading value converted to USD; ratios are currency-neutral unless currency_mismatch is True",
                 "Share of up to 4 annual year-end trailing P/E points at or below today's trailing P/E (coarse)",
                 "EBIT x 0.79 / (debt + equity - cash); approximation",
                 "Unaudited, may be stale or missing; check data_quality before relying on a figure"],
    })

    stamp_path = os.path.join(OUT_DIR, f"market_data_{TODAY}.xlsx")
    sheets = {
        "readme": readme,
        "summary": summary,
        "estimates": pd.concat(estimates, ignore_index=True) if estimates else pd.DataFrame(),
        "statements": pd.concat(statements, ignore_index=True) if statements else pd.DataFrame(),
        "prices": prices.reset_index().rename(columns={"index": "date", "Date": "date"}),
        "correlations": corr_matrix.reset_index(),
        "data_quality": quality,
    }
    try:
        with pd.ExcelWriter(stamp_path) as xw:
            for name, df in sheets.items():
                df.to_excel(xw, sheet_name=name, index=False)
        with pd.ExcelWriter(os.path.join(OUT_DIR, "market_data_latest.xlsx")) as xw:
            for name, df in sheets.items():
                df.to_excel(xw, sheet_name=name, index=False)
    except Exception as e:
        log.error("Excel write failed (%s); writing CSV files instead", e)
        for name, df in sheets.items():
            df.to_csv(os.path.join(OUT_DIR, f"{name}_{TODAY}.csv"), index=False)
    summary.to_csv(os.path.join(OUT_DIR, "summary_latest.csv"), index=False)
    quality.to_csv(os.path.join(OUT_DIR, "data_quality_latest.csv"), index=False)
    # Small status file the monthly report reads first
    import json
    with open(os.path.join(OUT_DIR, "pull_status.json"), "w") as f:
        json.dump({"pulled_on": TODAY, "tickers": len(records),
                   "with_price": int(summary["price"].notna().sum()) if "price" in summary else 0,
                   "with_eps_fy2": int(summary["eps_fy2"].notna().sum()) if "eps_fy2" in summary else 0,
                   "issues": len(issues)}, f, indent=1)
    log.info("Done: %d tickers, %d issues. Output in %s", len(records), len(issues), OUT_DIR)


if __name__ == "__main__":
    main()
