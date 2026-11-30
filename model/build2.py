import os
from build_tables import *
from params import P_
from cover import COVER
from cover2 import NEW
from prof2 import PROF2, CONV2
import build as B
COVER.update(NEW)
import markdown, numpy as np
RK=pd.read_pickle('RISK.pkl'); SENS=pd.read_pickle('SENS.pkl')
PROF2['BAB.L']['overview']="UK defence engineering: nuclear submarine and naval base support (Devonport, Faslane, Rosyth), warship building (Type 31), military aviation training and civil nuclear. FY26 (to March) revenue £5.18bn (+8%); underlying operating margin 8.2% excluding a £140m Type 31 charge; contract backlog £9.8bn, down from £10.4bn; net debt £329m. About 70% of FY27 revenue was already under contract in April [59]."
B.PROF['MSFT']['differ']+=" <em>Rulebook note (§4): our 24x base P/E is 33% above the mechanical 18x. Reason: the cloud median is pulled down by Oracle at 10x, which fails our dilution and cash tests; Microsoft is the only big spender expected to keep positive 2027 free cash flow; it trades at 21x today.</em>"
PROF2['ASM.AS']['differ']+=" <em>Rulebook note (§4): our 22x base P/E is 24% above the mechanical 18x. Reason: its closest equipment peers ASML (22.5x) and KLA (20.4x) trade at or above it, and it has given the clearest 2027 revenue guide in the group. It is also marked fragile: at 2 P/E points lower its expected return is about 0%. It is the first holding to go if anything weakens.</em>"

B.PROF.update(PROF2); B.CONV.update(CONV2)
_ccy=B.ccy
def ccy2(t): return 'GBp ' if D.loc[t].currency=='GBp' else _ccy(t)
B.ccy=ccy2
css=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'base_css.txt')).read()

HOLD=['NVDA','TSM','AVGO','AMAT','ASM.AS','MSFT','META','BAB.L']
H=pd.read_pickle('W.pkl').to_dict(); B.H=H
CONV=B.CONV; PROF=B.PROF
AIW=sum(H[t] for t in HOLD[:5]); CLW=H['MSFT']+H['META']; DFW=H['BAB.L']
NAVY='#0a2a5e'; BLUE='#5b8fd6'; TEAL='#2a9d8f'
THC={'AI infrastructure':NAVY,'Cloud platforms':BLUE,'Defence':TEAL}

# sources: reuse report sources then add coverage sources
SRC=list(B.SRC)  # 1..29
SRC+= [("AMD Q3 2026 results (Let's Data Science)","https://letsdatascience.com/news/amd-reports-record-q3-as-data-center-revenue-rises-97-d2aab34a"),  # 30
("Constellation Research, AMD Q3 2026","https://www.constellationr.com/insights/news/amd-q3-shines-data-center-revenue-nearly-doubles"),  #31
("MarketBeat, Micron fiscal Q4 2026 call highlights","https://www.marketbeat.com/instant-alerts/transcript-micron-technology-q4-earnings-call-highlights-2026-09-30/"),  #32
("SK hynix, 3Q26 results; Korea Times on HBM4","https://news.skhynix.com/q3-2026-business-results/"),  #33
("ASML Q3 2026 results (Form 6-K); investingLive on supply","https://www.sec.gov/Archives/edgar/data/0000937966/000162828026065813/pressreleasefinancialresul.htm"),  #34
("MarketBeat, Lam Research call highlights; Finviz release","https://www.marketbeat.com/instant-alerts/transcript-lam-research-q1-earnings-call-highlights-2026-10-21/"),  #35
("The Motley Fool via Webull, Arista Q3 2026 call","https://www.webull.com/news/15866284470803456"),  #36
("Quartr, Coherent fiscal Q1 2027","https://quartr.com/events/coherent-corp-cohr-q1-2027_33bmnuGK"),  #37
("Newsquawk, Nebius Q3 2026 and 2027 outlook","https://www.newsquawk.com/headlines/nebius-group-nv-nbis-q3-2026-usd-adj-ebitda-4658mln-exp-3518mln-revenue-9808mln-exp-9072mln"),  #38
("Neoteo, Alphabet Q3 2026 free cash flow","https://www.neoteo.com/en/alphabets-q3-2026-results-search-and-cloud-grow-free-cash-flow-is-negative"),  #39
("Let's Data Science, Google Cloud backlog","https://letsdatascience.com/blog/google-cloud-doubled-alphabet-burned-9-billion-cash"),  #40
("Securities.io, Amazon Q3 2026","https://www.securities.io/amazon-q3-net-sales-rise-12-to-201-9-billion-as-aws-grows-39/"),  #41
("Oracle, Q1 FY2027 results","https://investor.oracle.com/investor-news/news-details/2026/Oracle-Announces-Q1-Results-Driven-by-Triple-Digit-Growth-in-Cloud-Infrastructure-Revenues/"),  #42
("CoreWeave Q3 2026 (Value Add Pulse)","https://valueaddvc.com/pulse/coreweave-q3-earnings-3-66b-revenue-132b-backlog-2026"),  #43
("Applied Materials, Q4 and fiscal 2026 results, 12 Nov 2026","https://ir.appliedmaterials.com/news-releases/news-release-details/applied-materials-announces-fourth-quarter-and-fiscal-year-2026"),  #44
("ASM International, Q3 2026 results, 27 Oct 2026","https://via.ritzau.dk/pressemeddelelse/15252679/asm-international-nv?publisherId=90446"),  #45
("Babcock, FY27 AGM trading update, 16 Sep 2026 (DirectorsTalk; AJ Bell)","https://www.directorstalkinterviews.com/babcock-trading-on-track-as-fy27-outlook-remains-unchanged/4121262619"),  #46
("UK Defence Journal, Babcock trading update and submarine support bridging agreement","https://ukdefencejournal.org.uk/?p=72392"),  #47
("Company Q3 2026 releases: Samsung Electronics, KLA, Tokyo Electron, Advantest (company investor-relations sites)",""),  #48
("Besi, Q2 and H1 2026 results","https://www.itiger.com/news/2653743637"),  #49
("Quartr, Amphenol Q3 2026","https://quartr.com/events/amphenol-aph-q3-2026_3gbj4Pqv"),  #50
("Nasdaq, Dell fiscal Q2 2027 backlog","https://www.nasdaq.com/articles/dells-95-billion-backlog-answers-ai-question"),  #51
("Lumentum, fiscal Q1 2027 results","https://investor.lumentum.com/financial-news-releases/news-details/2026/Lumentum-Announces-First-Quarter-of-Fiscal-Year-2027-Financial-Results/default.aspx"),  #52
("Janes, Saab Q3 2026 bookings","https://www.janes.com/defence-intelligence-insights/defence-news/industry/aircraft-and-naval-systems-orders-boost-saabs-q3-bookings"),  #53
("BAE Systems, market update, 12 Nov 2026","https://www.baesystems.com/en/article/market-update-nov-2026"),  #54
("Großwald, Hensoldt and Leonardo H1 2026","https://www.grosswald.org/hensoldt-leonardo-h1-2026-results-order-intake-doubles-10-4-billion-backlog-leonardo-guidance-upgrade/"),  #55
("Baird Maritime / Reuters, Thales H1 2026","https://www.bairdmaritime.com/security/naval/unmanned-naval-systems/thales-profit-margins-beat-estimates-as-military-spending-surges"),  #56
("Defence-Industry.eu, RENK nine-month 2026","https://defence-industry.eu/renk-orders-rise-33-6-as-military-vehicle-demand-pushes-backlog-to-record-e7-6-billion/"),  #57
("StockHub, Hanwha Aerospace Q3 2026","https://stockhub.kr/en/insights/view_1793256384389_hm751cjza"),  #58
("Babcock, FY26 results statement, 22 Jun 2026","https://www.babcockinternational.com/wp-content/uploads/2026/06/Babcock-FY26-results-statement-22.06.26-.pdf"),  #59
("Forbes Italia, Rheinmetall second guidance cut, 5 Nov 2026","https://forbes.it/2026/11/05/rheinmetall-crolla-del-17-dopo-il-secondo-taglio-delle-stime-giu-anche-leonardo"),  #60
("Korea JoongAng Daily, Hanwha Aerospace Q3 earnings shock","https://koreajoongangdaily.com/business/hanwha-aerospace-hit-by-earnings-shock-as-q3-profit-falls-short-of-expectations/12944636"),  #61
]
# CoreWeave refs [19][20] in cover -> map to 43 and report 1's sources not in list; replace
COVER['CRWV']['ov']=COVER['CRWV']['ov'].replace('[19][20]','[43]')

extra_css=open('/home/claude/r2/extra_css.txt').read() if False else ''
def style():
    return '''<style>
h2.at{font-size:22px;line-height:1.25;display:block} h2.at .n{display:block;margin-bottom:4px}
.kicker{font-size:11.5px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:var(--accent);margin:0 0 2px}
.src{font-size:11.5px;color:var(--muted);margin-top:6px;max-width:none}
th{white-space:normal;vertical-align:bottom} td.num,th.num{white-space:normal} td.name{white-space:normal;min-width:110px}
table.st{font-size:13px} table.st td{padding:6px 8px} table.st th{padding:7px 8px} table.st td.num{white-space:nowrap}
.tk{font-family:var(--body);font-size:11px;font-weight:600;color:var(--muted);letter-spacing:.04em}
.tiles{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin:6px 0 18px}
@media (max-width:760px){.tiles{grid-template-columns:1fr 1fr}}
.tile{border:1px solid var(--rule);border-top:3px solid var(--brand);padding:12px 14px;background:#fff}
.tile .l{font-size:11px;text-transform:uppercase;letter-spacing:.07em;color:var(--muted);font-weight:600}
.tile .v{font-family:var(--display);font-size:28px;font-weight:600;color:var(--ink);line-height:1.15;font-variant-numeric:tabular-nums}
.tile .s{font-size:12.5px;color:var(--muted)}
.alloc{display:flex;height:46px;gap:2px;margin:6px 0 8px}
.alloc div{display:flex;align-items:center;justify-content:center;color:#fff;font-size:12.5px;font-weight:600;border-radius:3px;overflow:hidden;white-space:nowrap}
.leg{display:flex;gap:18px;font-size:12.5px;color:var(--muted);flex-wrap:wrap}
.leg i{display:inline-block;width:11px;height:11px;border-radius:2px;margin-right:6px;vertical-align:-1px}
.km{counter-reset:km;list-style:none;padding:0;margin:0;max-width:none}
.km li{counter-increment:km;position:relative;padding:9px 0 9px 36px;border-bottom:1px solid var(--rule);margin:0}
.km li::before{content:counter(km);position:absolute;left:0;top:9px;width:24px;height:24px;border-radius:50%;background:var(--brand);color:#fff;font-size:12px;font-weight:600;display:flex;align-items:center;justify-content:center}
.km b{color:var(--brand)}
.panel{background:var(--panel);padding:16px 18px;margin-top:14px}
.panel h3{margin-top:0}
.two{display:grid;grid-template-columns:1fr 1fr;gap:24px} @media (max-width:760px){.two{grid-template-columns:1fr}}
.hbar{display:grid;grid-template-columns:150px 1fr 54px 44px;gap:8px 10px;align-items:center;font-size:13.5px}
.hbar .trk{position:relative;height:18px;background:#eef1f5;border-radius:2px}
.hbar .fill{position:absolute;left:0;top:0;bottom:0;border-radius:0 3px 3px 0}
.hbar .ln{position:absolute;top:-4px;bottom:-4px;width:0;border-left:1.5px dashed #6b7686}
.hbar .num{text-align:right;font-variant-numeric:tabular-nums;font-weight:600}
.hm th{background:#fff;color:var(--brand);border-bottom:2px solid var(--brand)} .hm th.num{text-align:center}
.hm td.c{text-align:center;font-weight:600;font-variant-numeric:tabular-nums;width:13%}
.r5{background:#0a2a5e;color:#fff}.r4{background:#2f5fa3;color:#fff}.r3{background:#8fb3e0;color:#0b1f3f}.r2{background:#cddcf0;color:#0b1f3f}.r1{background:#eef3fa;color:#0b1f3f}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:14px;margin-top:10px}
.hc{border:1px solid var(--rule);border-left:5px solid var(--brand);padding:12px 14px;background:#fff}
.hc.cl{border-left-color:#5b8fd6}
.hc.df{border-left-color:#2a9d8f}
.hc h4{margin:0;font-family:var(--display);font-size:18px}
.hc .row{display:flex;justify-content:space-between;font-size:13px;margin-top:6px}
.hc .big{font-size:22px;font-weight:600;font-variant-numeric:tabular-nums}
.hc .kt{font-size:12.5px;color:var(--muted);margin-top:8px;border-top:1px solid var(--rule);padding-top:6px}
.vbar{display:flex;flex-wrap:wrap;gap:8px 22px;align-items:baseline;background:var(--panel);border-left:3px solid var(--brand);padding:10px 14px;margin-top:10px;font-size:13.5px}
.vbar strong{color:var(--brand)}
.co{border:1px solid var(--rule);border-top:4px solid var(--brand);padding:16px 18px;margin-top:18px}
.cohead{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:8px;border-bottom:1px solid var(--rule);padding-bottom:8px}
h3.con{font-family:var(--display);font-size:22px;margin:0;color:var(--ink)}
.rate{display:flex;gap:12px;align-items:center;font-size:13px}
.kd{display:grid;grid-template-columns:repeat(6,1fr);gap:0;border-bottom:1px solid var(--rule);margin-bottom:12px} @media (max-width:760px){.kd{grid-template-columns:repeat(3,1fr)}}
.kd div{padding:8px 10px 8px 0} .kd span{display:block;font-size:10.5px;text-transform:uppercase;letter-spacing:.07em;color:var(--muted);font-weight:600}
.kd b{font-size:15px;font-variant-numeric:tabular-nums} .kd em{font-style:normal;font-size:12.5px}
.co h4,.cvc h4{font-size:12px;text-transform:uppercase;letter-spacing:.07em;color:var(--brand);margin:12px 0 4px}
.co p{font-size:14px}
table.mini{font-size:13px} table.mini td{padding:5px 8px} table.mini th{padding:6px 8px} .kv2 td:first-child{color:var(--muted)}
.cvg{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:12px} @media (max-width:760px){.cvg{grid-template-columns:1fr}}

.cvc{border:1px solid var(--rule);border-top:3px solid #8fb3e0;padding:12px 14px;font-size:13.5px}
.cvc h3{font-family:var(--display);font-size:17px;margin:0 0 2px;color:var(--ink)}
.cvc .vd{font-weight:600;color:var(--warn);font-size:13px;margin-bottom:6px}
.cvc p{margin:0 0 6px;font-size:13.5px}
.cvc .snap{display:flex;gap:16px;flex-wrap:wrap;font-size:12.5px;color:var(--muted);border-top:1px solid var(--rule);padding-top:6px;margin-top:6px}
.cvc .snap b{color:var(--ink)}
.chips{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0}
.sc{font-size:12.5px;border:1px solid var(--rule);padding:3px 8px;border-radius:12px;background:#fff}
.sc.buy{border-color:#0f7a4a;color:#0f7a4a;font-weight:600}.sc.trap{color:#8a5a00}.sc.exp{color:#b3261e}
details{border:1px solid var(--rule);margin-top:10px;background:#fff}
details summary{cursor:pointer;padding:10px 14px;font-weight:600;color:var(--brand);font-size:13.5px}
details[open] summary{border-bottom:1px solid var(--rule)}
details .in{padding:10px 14px}
.dec{border-left:3px solid var(--warn);background:#fbf6ea;padding:10px 14px;margin-top:12px}
.dec h3{color:var(--warn);font-size:12px;text-transform:uppercase;letter-spacing:.08em;margin-bottom:6px}
.note{border:1px dashed var(--accent);background:#f7faff;color:var(--accent);font-size:12.5px;padding:8px 12px}
.small{font-size:12.5px}
.thg{font-family:var(--display);font-size:18px;color:var(--brand);margin:22px 0 4px;border-bottom:1px solid var(--rule);padding-bottom:4px}
</style>'''

def alloc_bar():
    segs=''
    for t in HOLD:
        col=THC[D.loc[t].theme]
        segs+=f'<div style="width:{H[t]*100:.1f}%;background:{col}" title="{D.loc[t,"name"]}: {H[t]*100:.1f}% of the sleeve">{t.split(".")[0]} {H[t]*100:.0f}%</div>'
    return f'<div class="alloc" role="img" aria-label="Sleeve allocation">{segs}</div><div class="leg"><span><i style="background:{NAVY}"></i>AI infrastructure {AIW*100:.1f}%</span><span><i style="background:{BLUE}"></i>Cloud platforms {CLW*100:.1f}%</span><span><i style="background:{TEAL}"></i>Defence {DFW*100:.1f}%</span></div>'

def theme_bars():
    rows=''
    for th,r in O.iterrows():
        sc=int(r.score); col=THC.get(th,NAVY) if sc>0 else ('#b9c2ce' if sc==0 else '#d9a19b')
        w=r.total/5*100
        rows+=f'<span>{th}</span><span class="trk"><span class="fill" style="width:{w:.1f}%;background:{col}"></span><span class="ln" style="left:50%"></span><span class="ln" style="left:70%"></span></span><span class="num">{r.total:.2f}</span><span class="num">{("%+d"%sc).replace("-","−") if sc else "0"}</span>'
    return f'<div class="hbar" role="img" aria-label="Theme totals with 2.5 and 3.5 lines">{rows}</div><p class="src">Bar = weighted total on a 0–5 scale. Dashed lines at 2.5 (below it the score turns negative) and 3.5 (above it +1). Coloured = weight this month (same colours as the allocation bar); grey = neutral; red = negative.</p>'

def heatmap():
    h='<div class="tw"><table class="hm"><thead><tr><th>Theme</th><th class="num">Growth 20%</th><th class="num">Earnings vs price 25%</th><th class="num">Scenario balance 15%</th><th class="num">Revisions &amp; momentum 15%</th><th class="num">Risk incl. volatility 25%</th></tr></thead><tbody>'
    for th,r in O.iterrows():
        h+=f'<tr><td class="name">{th}</td>'+''.join(f'<td class="c r{int(x)}">{int(x)}</td>' for x in [r.G,r.E,r.S,r.R,r.K])+'</tr>'
    return h+'</tbody></table></div>'

def scen_svg():
    sl=list(RK['sl']); q=[20,-10,-30,25]; tq=list(RK['tq']); lab=['A Flywheel 45%','B Digestion 35%','C Funding break 15%','D Scaling race 5%']
    W,Hh=860,290; z=130; sc=1.5; g=''
    for i in range(4):
        x0=40+i*210
        for j,(v,col,nm) in enumerate([(sl[i],NAVY,'Sleeve'),(q[i],'#9aa7b8','QQQ'),(tq[i],'#c98a3a','TQQQ (est.)')]):
            x=x0+j*56; hgt=abs(v)*sc; y=z-hgt if v>0 else z
            g+=f'<rect x="{x}" y="{y:.1f}" width="38" height="{hgt:.1f}" rx="3" fill="{col}"><title>{nm} {lab[i]}: {v:+.0f}%</title></rect>'
            ty=y-5 if v>0 else y+hgt+14
            g+=f'<text x="{x+19}" y="{ty:.1f}" text-anchor="middle" font-size="13" fill="#111">{v:+.0f}%</text>'.replace('-','−')
        g+=f'<text x="{x0+78}" y="{Hh-4}" text-anchor="middle" font-size="13" fill="#55606e">{lab[i]}</text>'
    return f'<svg viewBox="0 0 {W} {Hh}" width="100%" style="max-width:900px" role="img" aria-label="Scenario returns: sleeve, QQQ and TQQQ"><line x1="30" x2="{W-10}" y1="{z}" y2="{z}" stroke="#55606e" stroke-width="1"/>{g}</svg><div class="leg"><span><i style="background:{NAVY}"></i>Sleeve as allocated</span><span><i style="background:#9aa7b8"></i>QQQ (benchmark)</span><span><i style="background:#c98a3a"></i>TQQQ, the position it replaces (estimate)</span></div>'

def risk_bars():
    def bar(x,col,op): return f'<span style="display:inline-block;vertical-align:middle;width:120px;height:10px;background:#eef1f5;border-radius:3px;margin-right:8px"><span style="display:block;height:10px;width:{x*100:.0f}%;background:{col};opacity:{op};border-radius:3px"></span></span>{x*100:.0f}%'
    rows=''.join(f'<tr><td class="name">{th}</td><td>{bar(RK["cap"].get(th,0),THC[th],.5)}</td><td>{bar(RK["risk"].get(th,0),THC[th],1)}</td></tr>' for th in ['AI infrastructure','Cloud platforms','Defence'])
    return f'<div class="tw"><table class="mini"><thead><tr><th>Theme</th><th>Share of capital</th><th>Share of risk</th></tr></thead><tbody>{rows}</tbody></table></div>'

def hold_cards():
    out=''
    for t in HOLD:
        v=VV.loc[t]; cl={'AI infrastructure':'','Cloud platforms':' cl','Defence':' df'}[D.loc[t].theme]; c=B.ccy(t)
        out+=f'''<div class="hc{cl}"><div class="kicker">{PROF[t]["theme"]}</div><h4>{D.loc[t,"name"]} <span class="tk">{t}</span></h4>
<div class="row"><span>Weight<br><span class="big">{H[t]*100:.1f}%</span></span><span>Expected 12m<br><span class="big {cls(v.exp_ret)}">{pct(v.exp_ret,0,True)}</span></span><span>Conviction<br><span class="big" style="font-size:17px">{CONV[t]}</span></span></div>
<div class="row"><span>Price {c}{v.price:,.2f}</span><span>Base {c}{v.base:,.0f}</span><span>Bear / bull {c}{v.bear:,.0f} / {c}{v.bull:,.0f}</span></div>
<div class="kt"><strong>At 2 P/E points lower:</strong> {pct(SENS.loc[t].exp_m2,0,True)}{' · <span style="color:#b3261e;font-weight:600">fragile</span>' if SENS.loc[t].exp_m2<0 else ''}{' · <strong>Staged entry:</strong> half now, half after 19 Nov results' if t=='BAB.L' else ''}</div>
<div class="kt"><strong>Kill test:</strong> {PROF[t]["kill"]}</div><p style="margin:6px 0 0"><a class="jump" href="#p-{t.replace('.','')}">Full profile →</a></p></div>'''
    return f'<div class="cards">{out}</div>'

def chips(th):
    out=''
    for t in D.index[D.theme==th]:
        v=V.loc[t]
        if t in H: c,lab='buy',f'{t} · held {H[t]*100:.0f}%'
        elif v.buy: c,lab='',f'{t} · passes, but its theme scores 0'
        elif v.call=='Expensive': c,lab='exp',f'{t} · expensive'
        elif not v.allpass: c,lab='trap',f'{t} · fails {", ".join(n for n,x in zip(TRAPN,v.traps) if not x).lower()}'
        elif not pd.isna(v.exp_ret): c,lab='',f'{t} · expected {pct(v.exp_ret,0,True)}, below hurdle'
        else: c,lab='',f'{t} · watch'
        out+=f'<span class="sc {c}">{lab}</span>'
    return f'<div class="chips">{out}</div>'

def profile(t):
    s=B.profile(t)
    s=s.replace(f'<b>{pct(B.H[t],1)}</b>',f'<b>{pct(H[t],1)}</b>')
    s=s.replace('<span class="chip c-rep">Hold in sleeve</span>','<span class="chip c-rep">Held</span>')
    return s

def cover_card(t):
    c=dict(COVER[t]); r=D.loc[t]; v=V.loc[t]
    if '{BUY}' in c['buy']:
        vv=VV.loc[t]
        bp=min((.25*vv.bear+.5*vv.base+.25*vv.bull)/1.10,(vv.bull+1.5*vv.bear)/2.5)
        c['buy']=c['buy'].replace('{BUY}',f'{B.ccy(t)}{bp:,.0f}')
    er='' if pd.isna(v.exp_ret) else f'<span>Expected 12m <b>{pct(v.exp_ret,0,True)}</b></span>'
    pe=num(r.pe_fy2,1,'x'); evs=num(r.ev_sales_fy2,1,'x')
    return f'''<div class="cvc" id="c-{t.replace('.','')}"><div class="kicker">{r.theme} · {c["sub"]}</div><h3>{r["name"]} <span class="tk">{t}</span></h3>
<div class="vd">{c["verdict"]}</div>
<p><span class="chip c-rep">Reported</span> {c["ov"]}</p>
<p><span class="chip c-ana">Analysis</span> {c["view"]}</p>
<p><strong>Becomes a buy candidate:</strong> {c["buy"]}. <strong>Key risk:</strong> {c["risk"]}.</p>
<div class="snap"><span>Mkt cap <b>{mcap(r.market_cap_usd)}</b></span><span>P/E FY2 <b>{pe}</b></span><span>EV/S FY2 <b>{evs}</b></span><span>EPS growth to FY2 <b>{pct(r.eps_cagr_fy0_fy2)}</b></span><span>1y vol <b>{pct(r.vol_1y)}</b></span>{er}</div></div>'''

def full_tables(th):
    return f'''<details><summary>Full fundamentals, valuation and decision tables: {th}</summary><div class="in">
<p class="kicker">Fundamentals</p>{fund_table(th)}<p class="kicker" style="margin-top:12px">Valuation</p>{val_table(th)}<p class="kicker" style="margin-top:12px">Decision</p>{dec_table(th,True)}</div></details>'''

RB_HTML=markdown.markdown(open('RULEBOOK.md').read().split('\n',2)[2].replace('\n  - ','\n    - '),extensions=['tables']).replace('<table>','<div class="tw"><table class="mini">').replace('</table>','</table></div>').replace('<h2>','<h4>').replace('</h2>','</h4>')
def sens_table():
    h='<div class="tw"><table class="mini"><thead><tr><th>Holding</th><th class="num">Our base P/E</th><th class="num">Mechanical P/E</th><th class="num">Difference</th><th class="num">Expected return</th><th class="num">At −2 P/E</th><th class="num">Upside/downside at −2</th><th>Flag</th></tr></thead><tbody>'
    for t in HOLD:
        x=SENS.loc[t]; fl=[]
        if x.dev>.2: fl.append('written reason')
        if x.exp_m2<0: fl.append('<span style="color:#b3261e;font-weight:600">fragile</span>')
        h+=f'<tr><td class="name">{D.loc[t,"name"]}</td><td class="num">{x.ours:.0f}x</td><td class="num">{x.mech:.1f}x</td><td class="num">{pct(x.dev,0,True)}</td><td class="num">{pct(x.exp,0,True)}</td><td class="num {cls(x.exp_m2)}">{pct(x.exp_m2,0,True)}</td><td class="num">{x.ud_m2:.1f}×</td><td>{" · ".join(fl) or "–"}</td></tr>'
    return h+'</tbody></table></div>'
srcs=''.join(f'<li>{"<a href=\""+u+"\">"+n+"</a>" if u else n}</li>' for n,u in SRC)
sc_rows=''.join(f'<tr><td class="name">{n}</td><td class="num">{a}</td><td class="num">{b}</td><td class="num">{c}</td><td class="num">{d}</td></tr>' for n,a,b,c,d in [
 ('QQQ (benchmark)','+20%','−10%','−30%','+25%'),('AI infrastructure','+45%','−20%','−45%','+70%'),('Cloud platforms','+20%','+10%','−20%','−5%'),('Power and grid','+30%','−15%','−35%','+40%')])
val_rows=''.join(f'<tr><td class="name">{D.loc[t,"name"]}</td><td class="num">{pct(a-1,0,True) if a!=1 else "in line"} · {b}x</td><td class="num">{pct(c-1,0,True)} · {d}x</td><td class="num">{pct(e-1,0,True)} · {f}x</td></tr>' for t,(a,b,c,d,e,f) in P_.items())

def cov_list(th): return [t for t in D.index[D.theme==th] if t not in H]
AI_COVER=cov_list('AI infrastructure'); CL_COVER=cov_list('Cloud platforms'); DF_COVER=cov_list('Defence')
NCOV=len(AI_COVER)+len(CL_COVER)+len(DF_COVER)
def sub_groups(lst):
    from collections import OrderedDict
    g=OrderedDict()
    for t in lst: g.setdefault(COVER[t]['sub'],[]).append(t)
    return ''.join(f'<div class="kicker" style="margin:14px 0 4px">{k} · {len(v)}</div><div class="cvg">{"".join(cover_card(t) for t in v)}</div>' for k,v in g.items())
html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Thematic Equities Monthly · November 2026</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600&family=Source+Serif+4:opsz,wght@8..60,500;8..60,600&display=swap" rel="stylesheet">
{css}{style()}</head><body>
<header class="mast"><div class="mast-in"><div><h1>Thematic Equities Monthly</h1><div class="sub">Report 2 · Theme allocation and stock selection · Edition 1 (revised)</div></div>
<div class="meta">18 November 2026<br>Data: 18 Nov pull (US prices intraday)<br>Next edition: 15 December 2026</div></div></header>
<div class="strip"><div class="wrap"><span class="legend"><span><span class="chip c-rep">Reported</span> company or data provider</span><span><span class="chip c-ana">Analysis</span> our reading</span><span><span class="chip c-est">Estimate</span> our numbers</span></span></div></div>
<nav class="toc" aria-label="Sections"><div class="wrap"><span class="toc-l">Jump to</span><a href="#front">Summary</a><a href="#s3">1 Themes</a><a href="#hold">2 Holdings &amp; risk</a><a href="#prof">3 Profiles</a><a href="#cov">4 Other companies</a><a href="#screen">5 Full screen</a><a href="#watch">6 Watch &amp; bench</a><a href="#meth">7 Rulebook</a><a href="#src">Sources</a></div></nav>
<main class="wrap">

<section id="front">
  <h2 class="at"><span class="n">SUMMARY · ALLOCATION</span>Eight stocks under a frozen rulebook: the same holdings, now sized by risk, and less than half the volatility of TQQQ</h2>
  <div class="tiles">
    <div class="tile"><div class="l">Themes with weight</div><div class="v">3 of 5</div><div class="s">AI infrastructure, cloud platforms, defence</div></div>
    <div class="tile"><div class="l">Holdings</div><div class="v">8</div><div class="s">From {len(D)} names screened · largest {max(H.values())*100:.0f}% ({D.loc[max(H,key=H.get),'name']})</div></div>
    <div class="tile"><div class="l">Expected 12m return</div><div class="v up">+{RK['exp']*100:.0f}%</div><div class="s">Stock values; +{np.dot([.45,.35,.15,.05],RK['sl']):.0f}% in theme scenarios</div></div>
    <div class="tile"><div class="l">Volatility vs QQQ</div><div class="v">{RK['res']['vol']*100:.0f}% <span style="font-size:15px;color:var(--muted)">vs 21%</span></div><div class="s">1.24× QQQ, ceiling 1.3× · TQQQ ≈ 3×</div></div>
  </div>
  <h3>Sleeve allocation</h3>
  {alloc_bar()}
  <div class="two" style="margin-top:16px">
    <div><ol class="km">
      <li><b>The rules are now frozen</b> (version 1.0, next review 17 February). Every change made tonight is logged with its effect. The first fully out-of-sample edition is December. <a class="jump" href="#meth">Rulebook →</a></li>
      <li><b>AI is one bet:</b> 60% of capital but 80% of the sleeve's risk. Weights now scale with each stock's volatility, so Nvidia rises to 17% and Applied Materials falls to 8%. <a class="jump" href="#hold">Risk →</a></li>
      <li><b>Against TQQQ, the swap cuts risk sharply.</b> In a funding break, TQQQ would lose an estimated 70%; the sleeve loses 34%. Expected return in the theme scenarios: sleeve +9%, TQQQ +3%. <a class="jump" href="#hold">Stress test →</a></li>
      <li><b>The picks depend on our multiples.</b> With every target P/E 2 points lower, only Nvidia keeps an expected return above +10%. Meta and ASM International turn slightly negative and are marked fragile. <a class="jump" href="#meth">Valuation checks →</a></li>
    </ol></div>
    <div><div class="dec" style="margin-top:0"><h3>What changed in this revision</h3><ul class="small" style="margin:0">
      <li>Rulebook v1.0 frozen, with a change log covering all ten changes since the first publish.</li>
      <li>Theme membership fixed: at least $5bn market cap, 6 analysts and a year of prices. Renk leaves the defence basket; scores unchanged.</li>
      <li>Buffer: a theme needs 3.60 to gain weight and keeps it until it falls below 3.40. Defence enters exactly at 3.60, the thinnest possible margin.</li>
      <li>Weights scaled by volatility; risk ceiling 1.3× QQQ (not binding at 1.24×). Stress test now also shows TQQQ.</li>
      <li>New checks: target P/E versus a mechanical default, the robustness test, and a forecast log. New trading rules: staged entry, trim at bull value, and cost logging.</li>
      <li>Data checks: news confirms the revisions fails at Rheinmetall (second guidance cut [60]) and Hanwha (Q3 deliveries slipped [61]). Babcock profile spot-checked against its annual results [59]; we added the backlog decline.</li>
    </ul></div>
    <p class="small" style="margin-top:10px">The sleeve is intended to replace TQQQ. QQQ stays as the benchmark; TQQQ appears in the stress test until the switch is complete. Disclosure: prepared with Claude, made by Anthropic, a watch name here.</p></div>
  </div>
</section>

<section id="s3">
  <h2 class="at"><span class="n">1 · THEME SCORES</span>Three themes score +1: AI on growth, cloud platforms on balance, defence on value</h2>
  {theme_bars()}
  <div class="two" style="margin-top:12px">
    <div><h3>Component ratings</h3>{heatmap()}<p class="src">Ratings 1–5 from fixed bands (section 7). Darker = better.</p></div>
    <div class="panel" style="margin-top:0"><h3>How close each theme is to the line</h3><ul class="small" style="margin:0">
      <li><strong>AI infrastructure (3.70):</strong> loses weight only below 3.40: the PEG would have to rise above 0.5 <em>and</em> another rating slip.</li>
      <li><strong>Cloud platforms (3.90):</strong> rises to +2 if revisions improve one notch.</li>
      <li><strong>Defence (3.60):</strong> enters at exactly the 3.60 buffer line. Once weighted, it keeps weight down to 3.40, so a one-notch slip no longer removes it, but two would.</li>
      <li><strong>Power and grid (3.35):</strong> needs 3.60 to enter under the buffer, i.e. one notch such as volatility below 1.3× QQQ (now 1.42×). Siemens Energy would then enter.</li>
      <li><strong>Cybersecurity (2.25):</strong> back to 0 after about a one-third de-rating.</li></ul></div>
  </div>
  <details><summary>Evidence behind each rating, and the weight calculation</summary><div class="in">{evidence_table()}
  <p class="small" style="margin-top:10px">Theme points = score × diversification. Cloud platforms and defence get ×1.2 because their basket correlations with AI are below 0.5. AI infrastructure is the AI basket itself, ×1.0. The points feed into each stock's raw weight (section 2).</p></div></details>
</section>

<section id="hold">
  <h2 class="at"><span class="n">2 · HOLDINGS AND RISK</span>Eight positions sized by risk: AI hardware dominates the risk, Microsoft, Meta and Babcock balance it</h2>
  {hold_cards()}
  <div class="panel"><h3>How the weights are built</h3>
  <p class="small" style="margin:0">Raw weight = 15% × conviction × theme points × volatility factor. The volatility factor compares each stock's volatility with the median of the sleeve's holdings in its theme, clipped to 0.67–1.5. Nvidia (39% volatility) gets ×1.26; Applied Materials (64%) gets ×0.76. Weights are then scaled to 100%. No stock reaches the 25% cap. AI is 60% of capital, under the 70% cap. The sleeve's volatility is 1.24× QQQ, under the 1.3× ceiling, so the ceiling does not bind. The ceiling is higher than the 1.2× first suggested because the sleeve replaces TQQQ, which runs at about 3× QQQ volatility.</p></div>
  <div style="margin-top:18px"><h3>Scenario stress test, 12-month returns</h3>{scen_svg()}
    <p class="src">Probability-weighted: sleeve +{np.dot([.45,.35,.15,.05],RK['sl']):.1f}%, QQQ +2.3%, TQQQ +{np.dot([.45,.35,.15,.05],RK['tq']):.1f}%. TQQQ is estimated as 3× QQQ compounded, less volatility drag at QQQ's 21% volatility; drag would be worse in a real crash. In scenario C the sleeve loses 3.7 points more than QQQ, inside the 5-point limit. Defence is treated as +10/+10/−10/+5 in these AI scenarios. Estimate.</p></div></div>
  <div class="two" style="margin-top:18px">
    <div><h3>Portfolio checks, past year at today's weights</h3>
      <table class="mini kv2"><tbody>
      <tr><td>Volatility: sleeve vs QQQ</td><td class="num">{RK["res"]["vol"]*100:.1f}% vs 21.2%</td></tr>
      <tr><td>Beta · correlation to QQQ</td><td class="num">{RK["res"]["beta"]:.2f} · {RK["res"]["corr"]:.2f}</td></tr>
      <tr><td>Max drawdown: sleeve vs QQQ</td><td class="num">{RK["res"]["mdd"]*100:.1f}% vs {RK["res"]["qmdd"]*100:.1f}%</td></tr>
      <tr><td>Correlation among the five AI names</td><td class="num">0.42–0.74</td></tr>
      <tr><td>Microsoft and Meta vs the AI names</td><td class="num">0.04–0.28</td></tr>
      <tr><td>Babcock vs every other holding</td><td class="num">0.00–0.16</td></tr>
      <tr><td>Theme weights (cap 70%)</td><td class="num">AI {AIW*100:.1f}% · cloud {CLW*100:.1f}% · defence {DFW*100:.1f}%</td></tr>
      <tr><td>Currency</td><td class="num">USD {RK["ccy"]["USD"]*100:.0f}% · GBP {RK["ccy"]["GBp"]*100:.0f}% · EUR {RK["ccy"]["EUR"]*100:.0f}%</td></tr></tbody></table>
      <p class="src">Backtest of today's weights over one year [5]. A description of risk, not a track record.</p></div>
    <div><h3>Share of capital vs share of risk</h3>{risk_bars()}<p class="src">Risk share = each theme's contribution to sleeve volatility. AI's risk share is reported each month; no cap applies under rulebook v1.0.</p></div>
  </div>
  <p class="small">Attribution against QQQ starts from these 18 November prices and first reports in December: theme choice, theme weights and stock picking.</p>
</section>

<section id="prof">
  <h2 class="at"><span class="n">3 · HOLDINGS: COMPANY PROFILES AND THESES</span>Each holding has a thesis we can check every quarter, and a kill test the daily brief watches every day</h2>
  <p class="small">New this month: Applied Materials, ASM International and Babcock. Prices in pence for Babcock, euros for ASM International.</p>
  {''.join(profile(t) for t in HOLD)}
</section>

<section id="cov">
  <h2 class="at"><span class="n">4 · EVERY OTHER COMPANY IN THE POSITIVE THEMES</span>{NCOV} more companies: why each is not held, and what would change that</h2>
  <p class="small">Most fail for one of three reasons: the price already reflects the growth (expensive, or expected return below 10%), estimates are falling, or the earnings are at a cyclical peak. Grouped by sub-segment.</p>
  <div class="thg">AI infrastructure · {len(AI_COVER)} not held</div>{chips('AI infrastructure')}
  {sub_groups(AI_COVER)}
  <div class="thg">Cloud platforms · {len(CL_COVER)} not held</div>{chips('Cloud platforms')}
  <div class="cvg">{''.join(cover_card(t) for t in CL_COVER)}</div>
  <div class="thg">Defence · {len(DF_COVER)} not held</div>{chips('Defence')}
  {sub_groups(DF_COVER)}
  <p class="src">"Buy below" prices are where expected return reaches +10% and upside reaches 1.5× downside on our current parameters. They still require the trap tests to pass. Estimate.</p>
</section>

<section id="screen">
  <h2 class="at"><span class="n">5 · FULL SCREEN</span>Every watchlist name, every month, by fixed rules</h2>
  <p class="small">Cheap = main multiple at least 15% below the theme median and at or below the 40th percentile of its own history; expensive is the mirror image; otherwise fair. Buy candidate = cheap or fair, passes all five trap tests, and has an expected return of at least +10% with upside at least 1.5× downside.</p>
  <div class="thg">AI infrastructure · +1</div>{chips('AI infrastructure')}{full_tables('AI infrastructure')}
  <div class="thg">Cloud platforms · +1</div>{chips('Cloud platforms')}{full_tables('Cloud platforms')}
  <div class="thg">Power and grid · 0</div>{chips('Power and grid')}{full_tables('Power and grid')}
  <div class="thg">Defence · +1</div>{chips('Defence')}{full_tables('Defence')}
  <div class="thg">Cybersecurity · −1</div>{chips('Cybersecurity')}{full_tables('Cybersecurity')}
  <p class="src">Data from our 18 Nov pull [5]. Own-history percentiles use only 1–4 annual points. Trailing EV/EBITDA mixes currencies for TSMC and ASML (shown n/m). Tokyo-listed P/E uses consensus EPS for our FY definitions and differs from Yahoo's forward P/E (fiscal years end in March). Anthropic has no price yet. EBIT margins above gross margin reflect Yahoo's trailing definitions (shown n/m).</p>
</section>

<section id="watch">
  <h2 class="at"><span class="n">6 · WATCH NAMES AND THE BENCH</span>No watch name qualifies this month; Siemens Energy is first in line if power turns positive</h2>
  <div class="cvg">
    <div class="cvc"><div class="kicker">Watch · AI models</div><h3>Anthropic <span class="tk">ANT</span></h3><div class="vd">Assessed from December</div>
      <p><span class="chip c-rep">Reported</span> Nasdaq trading is expected to start on 19 November [7]. The offer is 825 million shares at $70–78 [8]. First-half 2026 revenue was $16.3bn, with an operating profit of $1.0bn in Q2 [9].</p>
      <p>Under the watch-name rule it would start at half size (up to 2.5% of the sleeve) until it has six months of trading.</p><p class="note">Disclosure: Claude, which prepares this report, is made by Anthropic.</p></div>
    <div class="cvc"><div class="kicker">Watch · Obesity</div><h3>Eli Lilly <span class="tk">LLY</span></h3><div class="vd">Below hurdle (+{VV.loc["LLY"].exp_ret*100:.0f}%)</div>
      <p><span class="chip c-rep">Reported</span> Q3 revenue grew 39% to $24.4bn, and 2026 guidance was raised to $91–92bn [25].</p><p>It becomes a buy candidate below about $1,345, or if next-year EPS estimates rise about 4%.</p></div>
    <div class="cvc"><div class="kicker">Watch · Space</div><h3>SpaceX <span class="tk">SPCX</span></h3><div class="vd">Not run</div>
      <p>35x next-year earnings, 81% volatility, no usable growth consensus, and under six months of trading. Q3 revenue grew 161% [28].</p></div>
    <div class="cvc"><div class="kicker">Bench · themes scoring 0</div><h3>Next in line</h3>
      <p><strong>Siemens Energy</strong> passes every stock test (expected +{VV.loc["ENR.DE"].exp_ret*100:.0f}%; grid orders up 28%, book-to-bill 1.48 [27]). <strong>Prysmian and Vertiv</strong> are below the hurdle. Defence names that miss are now covered in section 4.</p></div>
  </div>
</section>

<section id="meth">
  <h2 class="at"><span class="n">7 · RULEBOOK, VALUATION CHECKS AND PARAMETERS</span>Every number above comes from these rules, which now change only at quarterly reviews</h2>
  <h3>Valuation checks on the holdings</h3>{sens_table()}
  <p class="src">Mechanical P/E = theme median FY2 P/E (excluding peak-earnings memory names) × √(stock growth ÷ theme growth), clipped to 0.8–1.2×. Above +20% needs a written reason in the profile (Microsoft, ASM International). "At −2 P/E" lowers bear, base and bull multiples by 2 points each. Estimate.</p>
  <details open><summary>Rulebook v1.0 (frozen 18 Nov 2026) and change log</summary><div class="in rb">{RB_HTML}</div></details>
  <details><summary>Rating bands and earlier method notes</summary><div class="in"><div class="two">
    <div><ul class="small">
      <li><strong>Growth</strong> (EPS growth a year to FY2): above 30% = 5; 20–30% = 4; 12–20% = 3; 5–12% = 2; below 5% = 1.</li>
      <li><strong>Earnings vs price</strong> (PEG): below 0.5 = 5; 0.5–0.8 = 4; 0.8–1.2 = 3; 1.2–2.0 = 2; above 2.0 = 1. Cybersecurity uses EV/Sales ÷ revenue growth.</li>
      <li><strong>Scenario balance</strong> (expected ÷ worst): above 0.4 = 5; 0.25–0.4 = 4; 0.1–0.25 = 3; 0–0.1 = 2; negative = 1.</li>
      <li><strong>Revisions and momentum:</strong> 3 + revision points (±2) + momentum points (±1), capped at 1–5.</li>
      <li><strong>Risk</strong> (basket volatility ÷ QQQ's): below 1.0 = 5; 1.0–1.3 = 4; 1.3–1.6 = 3; 1.6–2.0 = 2; above 2.0 = 1.</li>
      <li><strong>Score:</strong> total 3.5–4.0 = +1, 4.0–4.5 = +2, 4.5 and above = +3. The neutral band 2.5–3.5 = 0 and gets no weight. Below 2.5 is negative.</li></ul></div>
    <div><ul class="small">
      <li><strong>Precision:</strong> tests are applied at the precision shown in the report: expected return to the nearest percent, upside/downside to one decimal.</li>
      <li><strong>Trap tests:</strong> revisions (fail if FY2 EPS fell more than 5% in 90 days); peak earnings (memory at cycle-high prices); debt, dilution, cash (net debt above <strong>4x</strong> EBITDA, shares up more than 5% in a year, or for hyperscalers projected next-year free cash flow below −$10bn); concentration; disruption.</li>
      <li><strong>Weights:</strong> only positive themes. Each buy candidate gets 15% × conviction (1.25 / 1.0 / 0.75) × theme points (score × diversification); everything is then scaled up together to 100%. Cap 25% per stock, 70% per theme, at most 2 per sub-segment. No QQQ. Trade only on moves above 5 points.</li>
      <li><strong>Watch names:</strong> up to two positions of up to 5% each, half size until six months of trading.</li></ul></div>
  </div></div></details>
  <details><summary>Scenario returns and valuation parameters (Estimate)</summary><div class="in"><div class="two">
    <div><div class="tw"><table class="mini"><thead><tr><th></th><th class="num">A 45%</th><th class="num">B 35%</th><th class="num">C 15%</th><th class="num">D 5%</th></tr></thead><tbody>{sc_rows}</tbody></table></div>
    <p class="src">Defence: 55% +25%, 30% −10%, 15% −25%. Cybersecurity: 60% +8%, 30% −30%, 10% −25%.</p></div>
    <div><div class="tw"><table class="mini"><thead><tr><th>Company</th><th class="num">Base</th><th class="num">Bear</th><th class="num">Bull</th></tr></thead><tbody>{val_rows}</tbody></table></div>
    <p class="src">Our EPS vs consensus FY2 · target P/E. These parameters change only with a written reason.</p></div>
  </div></div></details>
</section>

<section id="src"><h2 class="at"><span class="n">SOURCES AND DISCLOSURES</span>Sources</h2><ol class="src">{srcs}</ol>
<p class="small" style="margin-top:10px">Research prepared for a personal investment process; not investment advice. Prepared with Claude, made by Anthropic, a watch name in this report.</p></section>
<footer><p>Thematic Equities Monthly, Edition 1 (third revision 18 Nov 2026: rulebook v1.0 frozen, risk-based weights, TQQQ comparison, valuation checks; earlier revisions: 70-company universe, defence +1, QQQ removed, 4x debt test). Next edition 15 December 2026.</p></footer>
</main></body></html>'''
import re
html=re.sub(r'GBp ([\d,\.]+)',r'\1p',html)
open('equity-monthly-v2.html','w').write(html); print(len(html))
