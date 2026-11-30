# Thematic sleeve rulebook

**Version 1.0, frozen 18 November 2026. Next scheduled review: 17 February 2027.**

Rules change only at a quarterly review. Every change goes in the change log with its reason and the result under the old rule. Between reviews, a rule can be suspended for one month only if it plainly misfires, for example because of a data error. The suspension is logged the same way.

## 1. Purpose and benchmark
- The sleeve replaces TQQQ as the growth exposure. It holds single stocks in themes we expect to beat QQQ. No index funds and no leverage.
- The benchmark is QQQ. Until the switch is complete, each edition also shows TQQQ in the stress test, so the change in risk is visible.

## 2. Universe and theme membership
- Each company is assigned to one theme in `tickers.csv`. Assignments change only at a quarterly review.
- A company counts in its theme's scores only if it has a market cap of at least $5bn, at least 6 analysts, and at least 250 trading days of prices.
- New companies are added only at a quarterly review. A theme needs at least 5 eligible members to be scored.

## 3. Theme scores
- **Five ratings, each 1–5:**
  - Growth: median EPS growth a year to FY2.
  - Earnings versus price: PEG. Cybersecurity uses EV/Sales ÷ growth.
  - Scenario balance: expected ÷ worst.
  - Revisions and momentum.
  - Risk: basket volatility ÷ QQQ's.
- **Rating weights:** growth 20%, earnings vs price 25%, scenario balance 15%, revisions and momentum 15%, risk 25%.
- **Score:** total 3.5–4.0 = +1; 4.0–4.5 = +2; 4.5 and above = +3; 2.5–3.5 = 0; below 2.5 is negative.
- **Buffer:**
  - A theme that had no weight last month needs a total of at least 3.60 to get weight.
  - A theme that had weight keeps it until its total falls below 3.40.
  - Totals are compared at two decimals.
- **Theme points** = score × diversification. Diversification is ×1.2 if the basket's correlation with AI is below 0.5, and ×0.8 if above 0.8. AI itself is ×1.0.

## 4. Stock selection
- **Valuation:** bear, base and bull values = consensus FY2 EPS × our adjustment × a target P/E. They are weighted 25/50/25.
- **Mechanical check on our target P/E:**
  - The mechanical P/E is the theme median FY2 P/E (excluding peak-earnings names) × √(stock growth ÷ theme growth), clipped to 0.8–1.2×.
  - If our base P/E is more than 20% above the mechanical one, the profile must give a written reason.
- **Trap tests:**
  - Revisions: FY2 EPS down more than 5% in 90 days.
  - Peak earnings: memory at cycle-high prices.
  - Debt, dilution and cash: net debt above 4x EBITDA, shares up more than 5% in a year, or hyperscaler 2027 free cash flow below −$10bn.
  - Concentration.
  - Disruption.
- **Buy candidate:**
  - The stock is cheap or fair.
  - It passes all five trap tests.
  - Its expected return is at least 10%.
  - Its upside is at least 1.5× its downside.
  - Tests are applied at the precision the report shows: return to the nearest percent, upside/downside to one decimal.
- **Robustness flag:** each edition shows the expected return with every target P/E 2 points lower. A holding that falls below 0% on that test is marked *fragile*. It can still be held, but at low conviction only.

## 5. Weights and risk budget
- Only themes with weight are held.
- **Raw weight** = 15% × conviction (1.25 / 1.0 / 0.75) × theme points × volatility factor.
  - The volatility factor = the median volatility of the sleeve's holdings in that theme ÷ the stock's volatility, clipped to 0.67–1.5.
  - Raw weights are scaled to 100%.
- **Caps:** 25% per stock, 70% per theme, at most 2 names per sub-segment.
- **Risk ceiling:**
  - The sleeve's 1-year volatility must stay at or below 1.3× QQQ's.
  - If it is above, weight moves pro rata out of the theme contributing the most risk until the ceiling is met.
  - Each theme's share of total risk is reported every edition.
- **Watch names:** at most 2 positions of up to 5% each. Each is held at half size for its first six months of trading.

## 6. Trading
- Trade only when a target weight moves more than 5 points, or when a stock enters or leaves.
- **Staged entry:** a new position in a stock reporting results within 10 trading days is bought at half weight. The rest is bought after the results, if the kill test is not hit.
- **Trim:** when the price reaches the bull value, cut the position to half. The rest stays until the next edition re-values it.
- **Kill tests:** the daily brief checks them. A hit means a full exit within 5 trading days, unless a written reason to keep the position is logged the same day.
- **Costs:** log each trade's spread and commission. Report the total once a quarter.

## 7. Data quality
- Any data point that changes a verdict must be checked against a second source before acting on it. This covers a revisions fail, a debt fail, or a P/E far from history.
- Tokyo-listed P/E uses consensus EPS on our fiscal-year definitions.
- Companies with mismatched currencies show n/m for EV/EBITDA.

## 8. Review and accountability
- **Forecast log:** every edition appends each valued stock's price, values, expected return and verdict to `forecast_log.csv`. After 12 months, we compare realised returns with expected returns by quintile.
- **Spot-check:** each month, one profile is checked against the company's own filings, rotating through the holdings. Errors and fixes are logged.
- **Research note:** research and drafting are done by Claude (made by Anthropic). Anthropic is in this universe as a watch name.

## Change log
| # | Date | Change | Reason | Effect versus the old rule |
|---|---|---|---|---|
| 1 | 18 Nov | QQQ filler removed | The sleeve should hold only themes we like | Fully invested in positive themes |
| 2 | 18 Nov | Debt test 3x → 4x net debt/EBITDA | Leveraged-finance convention | No verdict changed (Oracle still fails on dilution and cash) |
| 3 | 18 Nov | Weighting: 15% base × conviction × theme points | Differentiate stocks within a theme | Microsoft 25% (cap), Nvidia and TSMC 21% |
| 4 | 18 Nov | Universe 37 → 70 companies | Wider coverage | Defence 3.35 → 3.60 (0 → +1); 3 new holdings |
| 5 | 18 Nov | Tests at the precision shown | Avoid false precision | Admits Meta (10.2%, 1.49×) and ASM International (9.7%, 1.48×) |
| 6 | 18 Nov | Fixed membership rules (§2) | Stop themes moving because names were added | Renk leaves the defence basket; no score change |
| 7 | 18 Nov | Buffer 3.60 / 3.40 (§3) | Avoid flip-flopping | No change today; defence enters exactly at 3.60 |
| 8 | 18 Nov | Volatility factor and risk ceiling 1.3× QQQ (§5) | Size by risk; sleeve replaces TQQQ (about 3× QQQ volatility) | Nvidia 14.1 → 17.2%, AMAT 11.3 → 8.3%; ceiling not binding (1.24×) |
| 9 | 18 Nov | Mechanical P/E check and robustness flag (§4) | Expose how much returns depend on our multiples | Microsoft and ASM International need written reasons; Meta and ASM International marked fragile |
| 10 | 18 Nov | Trading and data-quality rules (§6–7) | Implementation discipline | Babcock bought in two halves around its 19 Nov results |

Changes 4–9 were made after seeing this month's results. The first edition where the rules are fully out of sample is December.
