from load import *
O=pd.read_pickle('scores.pkl'); V=pd.read_pickle('V.pkl'); VV=pd.read_pickle('VV.pkl'); D=pd.read_pickle('D.pkl')
T=pd.read_pickle('themes.pkl')

def pct(x,d=0,sign=False):
    if pd.isna(x): return '<span class="fl">n/a</span>'
    if round(x*100,d)==0: return "0%"
    s=f"{x*100:+.{d}f}%" if sign else f"{x*100:.{d}f}%"
    return s.replace('-','−')
def num(x,d=1,suf=''):
    if pd.isna(x): return '<span class="fl">n/a</span>'
    return (f"{x:,.{d}f}{suf}").replace('-','−')
def cls(x,good=0):
    if pd.isna(x): return ''
    return 'up' if x>good else 'dn' if x<good else ''
def mcap(x): return '<span class="fl">n/a</span>' if pd.isna(x) else (f"${x/1e12:.2f}tn" if x>=1e12 else f"${x/1e9:.0f}bn")

THEMES=['AI infrastructure','Cloud platforms','Power and grid','Defence','Cybersecurity','Watch']

# ---------- theme score table ----------
def score_table():
    h=['<div class="tw"><table><thead><tr><th>Theme</th><th class="num">Growth 20%</th><th class="num">Earnings vs price 25%</th><th class="num">Scenario balance 15%</th><th class="num">Revisions &amp; momentum 15%</th><th class="num">Risk incl. volatility 25%</th><th class="num">Weighted total</th><th class="num">Score</th></tr></thead><tbody>']
    for th,r in O.iterrows():
        sc=int(r.score); scs=f"{sc:+d}" if sc else "0"
        c='up' if sc>0 else 'dn' if sc<0 else 'fl'
        h.append(f'<tr><td class="name">{th}</td><td class="num">{r.G}</td><td class="num">{r.E}</td><td class="num">{r.S}</td><td class="num">{r.R}</td><td class="num">{r.K}</td><td class="num"><strong>{r.total:.2f}</strong></td><td class="num {c}"><strong>{scs.replace("-","−")}</strong></td></tr>')
    h.append('</tbody></table></div>')
    return ''.join(h)

def evidence_table():
    h=['<div class="tw"><table><thead><tr><th>Theme</th><th>Growth: consensus EPS growth a year to FY2</th><th>Earnings vs price</th><th>Scenario balance: expected ÷ worst</th><th>Revisions (90d) · 6m vs QQQ</th><th>Basket volatility ÷ QQQ</th></tr></thead><tbody>']
    for th,r in O.iterrows():
        t=T.loc[th]
        g=f"Revenue {pct(t.rev_g)} (EPS distorted)" if th=='Cybersecurity' else pct(t.eps_cagr)
        h.append(f'<tr><td class="name">{th}</td><td>{g}</td><td>{r.emet}</td><td>{num(r.ev,1)}% ÷ {num(abs(r.worst),0)}% = {r.sr:.2f}'.replace('-','−')+f'</td><td>{pct(t.rev90,1,True)} · {pct(t.rel6m,1,True)}</td><td>{pct(t.vol)} ÷ 21% = {r.volratio:.2f}</td></tr>')
    h.append('</tbody></table></div>')
    return ''.join(h)

def weight_table():
    h=['<div class="tw"><table><thead><tr><th>Theme</th><th class="num">Score</th><th class="num">Correlation with AI basket</th><th class="num">Diversification</th><th class="num">Points</th><th class="num">Budget</th><th class="num">Weight in sleeve</th></tr></thead><tbody>']
    for th,r in O.iterrows():
        t=T.loc[th]; sc=int(r.score)
        dv='×1.0 (is AI)' if th=='AI infrastructure' else f"×{r.dv:.1f}"
        bud='Pooled' if sc>0 else 'To QQQ'
        h.append(f'<tr><td class="name">{th}</td><td class="num">{("%+d"%sc if sc else "0").replace("-","−")}</td><td class="num">{t.corr_ai:.2f}</td><td class="num">{dv}</td><td class="num">{r.points:.1f}</td><td class="num">20% · {bud}</td><td class="num"><strong>{pct(r.weight,1)}</strong></td></tr>')
    qqq=1-O.weight.sum()
    h.append(f'<tr class="tot"><td class="name">QQQ (default holding)</td><td class="num">–</td><td class="num">–</td><td class="num">–</td><td class="num">–</td><td class="num">3 × 20%</td><td class="num"><strong>{pct(qqq,1)}</strong></td></tr>')
    h.append('</tbody></table></div>')
    return ''.join(h)

# ---------- stock tables ----------
def fund_table(th):
    names=D.index[D.theme==th]
    h=['<div class="tw"><table class="st"><thead><tr><th>Company</th><th>Sub-segment</th><th class="num">Mkt cap</th><th class="num">Rev growth FY1 / FY2</th><th class="num">EPS growth a yr to FY2</th><th class="num">Gross / EBIT margin</th><th class="num">FCF margin</th><th class="num">SBC % rev</th><th class="num">ROIC</th><th class="num">Net debt / EBITDA</th><th class="num">Shares 1y</th></tr></thead><tbody>']
    for t in names:
        r=D.loc[t]
        h.append(f'<tr><td class="name">{r["name"]} <span class="tk">{t}</span></td><td>{r.subsegment}</td><td class="num">{mcap(r.market_cap_usd)}</td><td class="num">{pct(r.rev_growth_fy1)} / {pct(r.rev_growth_fy2)}</td><td class="num">{pct(r.eps_cagr_fy0_fy2)}</td><td class="num">{pct(r.gross_margin_ttm)} / {('<span class=fl>n/m</span>' if (not pd.isna(r.ebit_margin_ttm) and not pd.isna(r.gross_margin_ttm) and r.ebit_margin_ttm>r.gross_margin_ttm) else pct(r.ebit_margin_ttm))}</td><td class="num">{pct(r.fcf_margin_ttm)}</td><td class="num">{pct(r.sbc_pct_revenue_ttm)}</td><td class="num">{pct(r.roic_approx)}</td><td class="num">{num(r.net_debt_to_ebitda,1,"x")}</td><td class="num">{pct(r.share_count_change_1y,0,True)}</td></tr>')
    h.append('</tbody></table></div>')
    return ''.join(h)

def val_table(th):
    names=D.index[D.theme==th]
    h=['<div class="tw"><table class="st"><thead><tr><th>Company</th><th class="num">Price</th><th class="num">P/E FY1 / FY2</th><th class="num">PEG FY2</th><th class="num">EV/Sales FY2</th><th class="num">EV/EBITDA trailing</th><th class="num">FCF yield</th><th class="num">P/E vs own history</th><th class="num">EPS revisions FY2, 90d</th><th class="num">3m return</th><th class="num">From 52w high</th><th class="num">Volatility 1y</th></tr></thead><tbody>']
    for t in names:
        r=D.loc[t]
        ccy={'USD':'$','EUR':'€','GBp':'p','SEK':'kr ','NOK':'kr ','KRW':'₩'}.get(r.currency,'')
        px=f"{ccy}{r.price:,.0f}" if r.price>=100 else f"{ccy}{r.price:,.2f}"
        if r.currency=='GBp': px=f"{r.price:,.0f}p"
        hist='n/a' if pd.isna(r.pe_trailing_vs_history_pct) else f"{int(round(r.pe_trailing_vs_history_pct*100))}th pct"
        eve='<span class="fl">n/m</span>' if (r.currency_mismatch is True or r.currency_mismatch==1 or t in ('TSM','ASML')) else num(r.ev_ebitda_trailing_yahoo,1,'x')
        h.append(f'<tr><td class="name">{r["name"]}</td><td class="num">{px}</td><td class="num">{num(r.pe_fy1,1)} / {num(r.pe_fy2,1)}</td><td class="num">{num(r.peg_fy2,2)}</td><td class="num">{num(r.ev_sales_fy2,1,"x")}</td><td class="num">{eve}</td><td class="num">{pct(r.fcf_yield_ttm,1)}</td><td class="num">{hist}</td><td class="num {cls(r.eps_rev_90d_fy2)}">{pct(r.eps_rev_90d_fy2,0,True)}</td><td class="num {cls(r.ret_3m)}">{pct(r.ret_3m,0,True)}</td><td class="num">{pct(r.from_52w_high,0)}</td><td class="num">{pct(r.vol_1y)}</td></tr>')
    h.append('</tbody></table></div>')
    return ''.join(h)

TRAPN=['Revisions','Peak earnings','Debt / dilution / cash','Concentration','Disruption']
def dec_table(th, weight_on):
    names=D.index[D.theme==th]
    h=['<div class="tw"><table class="st"><thead><tr><th>Company</th><th>Main multiple · vs theme median</th><th>Valuation call</th><th>Trap tests: revisions · peak earnings · debt/dilution/cash · concentration · disruption</th><th class="num">Expected 12m return</th><th class="num">Upside ÷ downside</th><th>Verdict</th></tr></thead><tbody>']
    for t in names:
        v=V.loc[t]; r=D.loc[t]
        rel='' if pd.isna(v.rel) else f" · {pct(v.rel,0,True)}"
        cc={'Cheap':'up','Expensive':'dn'}.get(v.call,'')
        tr=' · '.join('<span class="up">Pass</span>' if x else '<span class="dn">Fail</span>' for x in v.traps)
        if v.buy: verdict='<span class="chip c-rep">Buy candidate</span>'
        elif v.call in ('Cheap','Fair') and not v.allpass: verdict='<span class="chip c-unc">Cheap for a reason</span>' if v.call=='Cheap' else '<span class="chip c-unc">Fails a trap test</span>'
        elif v.call=='Expensive': verdict='<span class="chip c-lik">Watch: too expensive</span>'
        elif not pd.isna(v.exp_ret): verdict='<span class="chip c-lik">Return below hurdle</span>'
        else: verdict='<span class="chip c-lik">Watch</span>'
        if th=='Watch': verdict='<span class="chip c-lik">See watch names</span>'
        h.append(f'<tr><td class="name">{r["name"]}</td><td>{v.metric}{rel}</td><td class="{cc}"><strong>{v.call}</strong></td><td class="small">{tr}</td><td class="num {cls(v.exp_ret,.10) if not pd.isna(v.exp_ret) else ""}">{pct(v.exp_ret,0,True) if not pd.isna(v.exp_ret) else "<span class=fl>not run</span>"}</td><td class="num">{num(v.ud,1,"x") if not pd.isna(v.ud) else "<span class=fl>–</span>"}</td><td>{verdict}</td></tr>')
    h.append('</tbody></table></div>')
    return ''.join(h)

def value_row(t):
    v=VV.loc[t]; r=D.loc[t]
    return v,r
