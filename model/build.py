import os
from build_tables import *
from params import P_
css=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'base_css.txt')).read()
H={'NVDA':.182*1.25/3.5,'TSM':.182*1.25/3.5,'AVGO':.182*1.0/3.5,'MSFT':.218*1.25/2,'META':.218*.75/2}
CONV={'NVDA':'High','TSM':'High','AVGO':'Medium','MSFT':'High','META':'Low'}

PROF={
'NVDA':dict(theme='AI infrastructure · Compute',
 overview="Designs the accelerators, networking and software that most AI data centres run on. Data centre was 93% of revenue in the October quarter. The new Vera Rubin rack platform began shipping in Q3. Chief executive Jensen Huang resigned on 12 November; CFO Colette Kress is interim CEO and a board investigation is still open [1][2].",
 thesis=[("Rubin keeps growth above 60% through fiscal 2028","Q3 revenue $115.8bn (+103%); Q4 guided to $130bn with no China data-centre sales assumed; fiscal 2028 growth outlook raised to 75% [1][3]","Q4 FY27 revenue (late February) at or above $126bn, the bottom of the guide"),
         ("Gross margin dip is a launch cost, not erosion","Q4 gross margin guided to 71–72%, which management calls the bottom [2]","Q1 FY28 gross margin guide of 72% or higher"),
         ("The leadership change does not cost customers","Results beat on every line under the interim CEO [3]","Permanent CEO named and board investigation closed by mid-2027")],
 differ="At ~9x next-year earnings, the market is pricing fiscal 2028 as the peak. We cut consensus EPS by 8% for margin and China risk and still find 41% upside to our base value. The bear case needs both an earnings miss and a multiple of 10x to lose 23%.",
 risks="Governance: the board investigation's findings are unknown. Custom chips (Broadcom, Google TPUs) take share at the largest buyers. A 2027 capex cut (scenario B). China export rules.",
 kill="Q4 FY27 revenue below $126bn, or the board investigation leads to a restatement",
 cats="Q4 FY27 results (late Feb 2027) · permanent CEO appointment · GTC conference (March)"),
'TSM':dict(theme='AI infrastructure · Foundry',
 overview="Makes nearly every leading-edge chip, for Nvidia, Broadcom, AMD, Apple and the hyperscalers' own designs. High-performance computing, mainly AI, was 68% of Q3 revenue. 2-nanometre wafers have started (8% of wafer revenue) [10][11].",
 thesis=[("Every AI chip, whoever designs it, goes through TSMC","Q3 US-dollar revenue $46.72bn (+41%), above guidance; 2026 growth raised to ~44%; Q4 guided to $52.3–54.3bn [10][12][29]","Q4 revenue within the $52.3–54.3bn guide (reports 14 January)"),
         ("AI accelerator revenue compounds at 50%+ to 2029","Management guided a mid-to-high-50s% growth rate for 2024–29 and said it will 'probably' be higher [13]","HPC at or above 65% of revenue"),
         ("Margins hold through the 2nm and overseas ramp","Gross margin 66.4%, within the 65–67% guide despite dilution [10][14]","Gross margin at or above 62% each quarter")],
 differ="The market treats TSMC as a cyclical foundry and applies 15x next-year earnings. In scenario B, where buyers chase efficiency with custom chips, TSMC still makes the chips, so it is the most scenario-balanced name in the theme. That is why it ranks first.",
 risks="Taiwan geopolitics, which no valuation captures. Overseas fabs dilute margins by 2–3 points. Customer concentration (Nvidia, Apple). ADR premium versus Taiwan shares.",
 kill="Gross margin below 62% for a quarter, or quarterly revenue below the bottom of guidance",
 cats="Q4 results and 2027 capex guide (14 Jan) · monthly sales (around the 10th) · price increases for 2027"),
'AVGO':dict(theme='AI infrastructure · Custom chips and networking',
 overview="Designs custom AI accelerators (Google's TPUs and chips for other hyperscalers and AI labs) and the Ethernet switch chips that connect them. It also owns VMware and other infrastructure software. AI semiconductors were ~56% of Q3 revenue [15].",
 thesis=[("Custom silicon wins when buyers chase efficiency","AI semiconductor revenue $16.7bn (+221%); Q4 guided to $21.7bn (+236%) [15]","Q4 FY26 AI revenue (9 December) at or above $21bn"),
         ("Fiscal 2027 AI revenue outlook of ~$115bn holds","Management raised its FY27 AI revenue outlook to $115bn [16]","Outlook reaffirmed or raised on 9 December"),
         ("Software cash flow funds the build","Q3 free cash flow $13.7bn (+95%) [15]","Free cash flow margin above 40%")],
 differ="This is our hedge inside the AI theme. If 2027 turns into a digestion year (scenario B), merchant GPUs suffer more than custom chips. The Google chip lease disclosed in Anthropic's prospectus, over $160bn, is direct evidence for that demand [17].",
 risks="Customer concentration: a handful of hyperscalers and AI labs. Rack-level systems dilute gross margin. Stock pay is 9.5% of revenue. The stock barely moved on strong Q3 results, so expectations are high.",
 kill="Q4 FY26 AI revenue below $21bn, or the fiscal 2027 AI outlook is cut",
 cats="Q4 FY26 results and FY27 guide (9 December) · custom-chip customer announcements"),
'MSFT':dict(theme='Cloud platforms · Self-funded',
 overview="Azure cloud, Microsoft 365 and Copilot, plus Windows and gaming. From fiscal 2027 it reports two segments, Agents and Infra, and Devices and Consumer. For the first time it now discloses Azure revenue in dollars: $33.2bn in the September quarter [18][19].",
 thesis=[("Azure growth stays above 40% while capacity comes online","Azure +48%, accelerating from 42%; Microsoft Cloud +30% to $63.9bn [18][20]","Azure growth at or above 40% (reports 27 January)"),
         ("The only big-four spender expected to stay cash-positive","Projected 2027 free cash flow +$33.6bn while Alphabet, Amazon and Meta turn negative [6]","Quarterly operating cash flow above capex"),
         ("A $677bn order book turns into revenue","Commercial remaining performance obligation +73% to $677bn [20]","Order book growth above 30%")],
 differ="Investors treat all hyperscalers as one capex trade. Microsoft is different: it funds the build from cash flow, has disclosed Azure revenue, and has the largest contracted backlog. It is the best fit for the theme's role as a hedge.",
 risks="Concentration of the order book in OpenAI-related contracts. Capacity delays at third-party data centres [19]; 2026 capex of about $170bn [21]. Cloud gross margin is falling as the AI mix rises (66%) [21].",
 kill="Azure growth below 35%, or quarterly capex above operating cash flow",
 cats="FQ2 results (27 January) · 2027 capex commentary · Copilot seat disclosures"),
'META':dict(theme='Cloud platforms · Self-funded',
 overview="Facebook, Instagram, WhatsApp and Messenger, used by 3.64bn people a day, monetised through advertising. It also builds frontier AI models (Muse) and AI agents [22][23].",
 thesis=[("AI is lifting ad prices, not just volumes","Q3 revenue +26%; price per ad +14%, impressions +10% [22]","Q4 revenue within the $73–76bn guide"),
         ("2027 capex stays affordable","2026 capex $135–145bn; no 2027 guide yet; projected 2027 free cash flow about −$3.5bn [6][23]","2027 capex guide (late January) of $185bn or less"),
         ("Muse becomes a second engine (option value)","More than 10m Muse accounts, ~25% daily use [23]","Monetisation plans disclosed")],
 differ="Low conviction, so a smaller weight. The ad business is accelerating and the stock is cheap for its growth. But governance is moving against outside shareholders: a new non-voting share class arrives in January 2027 [24]. Litigation also cost $9.9bn this quarter, part of a settlement of up to $18.6bn [22]. Capex is open-ended.",
 risks="Capex escalation without a guide. Regulatory and legal costs. Stock pay is 11% of revenue. The new non-voting share class dilutes future voting influence.",
 kill="2027 capex guide above $185bn, or revenue growth below 18%",
 cats="Q4 results and 2027 capex guide (27 January) · Class C share issuance (January)"),
}
SRC=[
("Nvidia, Q3 FY2027 results, 17 Nov 2026","https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027"),
("Nvidia Q3 FY2027 earnings call transcript","https://www.fool.com/earnings/call-transcripts/2026/11/18/nvidia-nvda-q3-2027-earnings-call-transcript/"),
("BBN Times, Nvidia under interim CEO Kress","https://www.bbntimes.com/financial/nvidia-earnings-q3-2027-results"),
("Thematic Equities Market Study (Report 1), 18 Nov 2026","https://claude.ai/artifact/Lt2bVdVBzXxL2pVYLGanpS"),
("Own market data pull (Yahoo Finance via yfinance), 18 Nov 2026",""),
("The Motley Fool via Webull, S&P 2027 capex and free cash flow projections","https://www.webull.com/news/15531008397992960"),
("Nasdaq Trader, Anthropic listing notice","https://nasdaqtrader.com/TraderNews.aspx?id=DTN2026-28"),
("The Wealth Advisor, Anthropic IPO terms","https://www.thewealthadvisor.com/article/anthropic-targets-november-19-ipo-14-trillion-valuation-and-64-billion-share-sale"),
("New Space Economy, what Anthropic's S-1 reveals","https://newspaceeconomy.ca/2026/10/26/what-does-anthropics-s-1-filing-reveal-about-its-business-finances-and-ipo-risks/"),
("TSMC Q3 2026 results (Form 6-K)","https://www.sec.gov/Archives/edgar/data/0001046179/000104617926000726/a3q26e_withguidancexfinal.htm"),
("FourWeekMBA, TSMC Q3 mix","https://fourweekmba.com/ai-tsmc-q3-revenue-rises-to-46-7b-with-a-66-4-gross-margin/"),
("Futurum, TSMC Q3 and full-year outlook","https://futurumgroup.com/?p=96944"),
("XenoSpectrum, TSMC AI accelerator growth comments","https://xenospectrum.com/tsmc-q3-2026-gross-margin-capex/"),
("XenoSpectrum, TSMC margin versus guidance","https://xenospectrum.com/en/tsmc-q3-2026-gross-margin-capex/"),
("Broadcom, Q3 FY2026 results","https://investors.broadcom.com/node/64671/pdf"),
("INDmoney, Broadcom FY2027 AI outlook","https://www.indmoney.com/blog/us-stocks/broadcom-q3-earnings-analysis-avgo-stock"),
("VKTR, Anthropic S-1 compute commitments","https://www.vktr.com/ai-market/anthropics-s1-shows-163b-in-revenue-and-compute-squeeze/"),
("Unite.AI, Microsoft FQ1 2027 results","https://www.unite.ai/?p=496953"),
("SiliconANGLE, Microsoft discloses Azure revenue","https://siliconangle.com/?p=852356"),
("Let's Data Science, Microsoft RPO $677bn","https://letsdatascience.com/news/microsoft-reports-19-revenue-growth-and-48-azure-growth-in-q-bd5ee9a7"),
("Zacks, Microsoft FQ1 details","https://www.zacks.com/stock/news/3018768/microsoft-q1-earnings-beat-estimates-as-cloud-accelerates"),
("Meta, Q3 2026 results","https://investor.atmeta.com/investor-news/press-release-details/2026/Meta-Reports-Third-Quarter-2026-Results/"),
("AP via ClickOnDetroit, Meta Q3 and Muse","https://www.clickondetroit.com/business/2026/10/21/meta-q3-revenue-tops-estimates-and-zuckerberg-says-muse-accounts-have-topped-10-million/"),
("Finviz/PR Newswire, Meta Class C stock","https://finviz.com/news/405782/meta-reports-third-quarter-2026-results"),
("Zacks, Lilly Q3 2026","https://www.zacks.com/stock/news/3018734/lly-stock-jumps-as-q3-earnings-beat-estimates-2026-sales-view-raised"),
("Quartr, Rheinmetall Q3 2026","https://quartr.com/events/rheinmetall-ag-rhm-q3-2026_oqaC7FD2"),
("Turbomachinery Magazine, Siemens Energy fiscal Q3","https://www.turbomachinerymag.com/view/siemens-energy-posts-record-backlog-joining-ge-vernova-and-baker-hughes-in-a-record-quarter-for-gas-turbines"),
("getquin, SpaceX Q3 and share price","https://app.getquin.com/pt/post/ubieVBxSON"),
("CryptoBriefing, TSMC Q4 2026 guidance","https://cryptobriefing.com/?p=397363"),
]

def ccy(t):
    c=D.loc[t].currency; return {'USD':'$','EUR':'€'}.get(c,'')
def profile(t):
    p=PROF[t]; v=VV.loc[t]; r=D.loc[t]; c=ccy(t)
    w=H[t]
    th=''.join(f'<tr><td class="name">{a}</td><td>{b}</td><td>{k}</td></tr>' for a,b,k in p['thesis'])
    return f'''
<article class="co" id="p-{t.replace('.','')}">
  <div class="cohead">
    <div><div class="kicker">{p['theme']}</div><h3 class="con">{r['name']} <span class="tk">{t}</span></h3></div>
    <div class="rate"><span class="chip c-rep">Hold in sleeve</span> <span class="cv">Conviction: <strong>{CONV[t]}</strong></span></div>
  </div>
  <div class="kd">
    <div><span>Price</span><b>{c}{r.price:,.2f}</b></div>
    <div><span>Base value 12m</span><b>{c}{v.base:,.0f} <em class="{cls(v.up_base)}">{pct(v.up_base,0,True)}</em></b></div>
    <div><span>Bear / bull</span><b>{c}{v.bear:,.0f} / {c}{v.bull:,.0f}</b></div>
    <div><span>Expected return</span><b class="{cls(v.exp_ret)}">{pct(v.exp_ret,0,True)}</b></div>
    <div><span>Weight in sleeve</span><b>{pct(w,1)}</b></div>
    <div><span>Market cap</span><b>{mcap(r.market_cap_usd)}</b></div>
  </div>
  <div class="two">
    <div>
      <h4>Business overview</h4><p>{p['overview']}</p>
      <h4>Where we differ from the market</h4><p>{p['differ']}</p>
      <h4>Key risks</h4><p>{p['risks']}</p>
    </div>
    <div>
      <h4>Valuation: bear / base / bull</h4>
      <div class="tw"><table class="mini"><thead><tr><th></th><th class="num">EPS FY2</th><th class="num">P/E</th><th class="num">Value</th><th class="num">vs price</th></tr></thead><tbody>
        <tr><td>Bear (25%)</td><td class="num">{c}{v.eps_cons*P_[t][2]:,.2f}</td><td class="num">{P_[t][3]}x</td><td class="num">{c}{v.bear:,.0f}</td><td class="num dn">{pct(v.down_bear,0,True)}</td></tr>
        <tr><td><strong>Base (50%)</strong></td><td class="num">{c}{v.eps_ours:,.2f}</td><td class="num">{P_[t][1]}x</td><td class="num"><strong>{c}{v.base:,.0f}</strong></td><td class="num {cls(v.up_base)}">{pct(v.up_base,0,True)}</td></tr>
        <tr><td>Bull (25%)</td><td class="num">{c}{v.eps_cons*P_[t][4]:,.2f}</td><td class="num">{P_[t][5]}x</td><td class="num">{c}{v.bull:,.0f}</td><td class="num up">{pct(v.bull/v.price-1,0,True)}</td></tr>
      </tbody></table></div>
      <p class="src">Consensus FY2 EPS {c}{v.eps_cons:,.2f}; our base {pct(v.ours_vs_cons,0,True) if abs(v.ours_vs_cons)>0.001 else "in line"} vs consensus. Upside ÷ downside {v.ud:.1f}x. Estimate.</p>
      <h4>Key data</h4>
      <table class="mini kv2"><tbody>
        <tr><td>Short interest</td><td class="num">{'n/a' if pd.isna(r.short_pct_float) else pct(r.short_pct_float,1)+' of float'}</td></tr>
        <tr><td>Insider activity (recent)</td><td class="num">{'n/a' if pd.isna(r.insider_buys_recent) else int(r.insider_buys_recent)} buys · {'n/a' if pd.isna(r.insider_sales_recent) else int(r.insider_sales_recent)} sales</td></tr>
        <tr><td>Average daily traded value</td><td class="num">${r.avg_daily_value_3m_usd/1e9:,.2f}bn</td></tr>
        <tr><td>Correlation with AI basket · 1y volatility</td><td class="num">{r.corr_ai_basket_1y:.2f} · {pct(r.vol_1y)}</td></tr>
        <tr><td>Currency</td><td class="num">{ {'GBp':'GBP (pence)'}.get(r.currency,r.currency)}{' (ADR)' if t=='TSM' else ''}</td></tr>
      </tbody></table>
    </div>
  </div>
  <h4>Investment thesis and how we track it</h4>
  <div class="tw"><table><thead><tr><th>Thesis point</th><th>Evidence today</th><th>Indicator we track (breaks the point if missed)</th></tr></thead><tbody>{th}</tbody></table></div>
  <div class="vbar"><span><strong>Kill test for the daily brief:</strong> {p['kill']}</span><span><strong>Catalysts:</strong> {p['cats']}</span></div>
</article>'''

