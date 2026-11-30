from load import *
O=pd.read_pickle('scores.pkl')
WL=[t for t in S.index if S.loc[t,'theme'] in list(TH)+['Watch']]
D=S.loc[WL].copy()
D['eps2']=D.price/D.pe_fy2
# theme medians
med=D.groupby('theme').pe_fy2.median(); meds=D.groupby('theme').ev_sales_fy2.median()
def call(t):
    r=D.loc[t]; th=r.theme
    if th=='Watch' or pd.isna(r.pe_fy2) or th=='Cybersecurity':
        m='EV/S FY2' if (pd.isna(r.pe_fy2) or th=='Cybersecurity') else 'P/E FY2'
        if th=='Watch': return m,np.nan,'n/a (watch)'
        rel=r.ev_sales_fy2/meds[th]-1
        return m,rel,('Cheap' if rel<=-.15 else 'Expensive' if rel>=.15 else 'Fair')
    rel=r.pe_fy2/med[th]-1; h=r.pe_trailing_vs_history_pct
    if rel<=-.15 and (pd.isna(h) or h<=.4): c='Cheap'
    elif rel>=.15 and (pd.isna(h) or h>=.6): c='Expensive'
    else: c='Fair'
    return 'P/E FY2',rel,c
FCF27={'GOOGL':-82.7,'AMZN':-60.1,'META':-3.5,'MSFT':33.6,'ORCL':-41.6}
PEAK={'MU','000660.KS','005930.KS'}; CONC={'CRWV','NBIS','CRDO','ALAB'}
def traps(t):
    r=D.loc[t]
    t1=not(r.eps_rev_90d_fy2<-.05)
    t2=t not in PEAK
    t3=not((r.net_debt_to_ebitda>4) or (r.share_count_change_1y>.05) or (FCF27.get(t,0)<-10))
    t4=t not in CONC
    t5=True
    return [t1,t2,t3,t4,t5]
rows=[]
for t in WL:
    m,rel,c=call(t); tr=traps(t)
    rows.append(dict(ticker=t,metric=m,rel=rel,call=c,traps=tr,allpass=all(tr)))
V=pd.DataFrame(rows).set_index('ticker')
# Scenario values (Estimate): base_adj, base_pe, bear_adj, bear_pe, bull_adj, bull_pe
from params import P_
val=[]
for t,(ba,bp,ea,ep,ua,up) in P_.items():
    r=D.loc[t]; e=r.eps2; px=r.price
    base=e*ba*bp; bear=e*ea*ep; bull=e*ua*up; exp=.25*bear+.5*base+.25*bull
    val.append(dict(ticker=t,price=px,eps_cons=e,eps_ours=e*ba,ours_vs_cons=ba-1,bear=bear,base=base,bull=bull,
        up_base=base/px-1,down_bear=bear/px-1,exp_ret=exp/px-1,ud=(bull-px)/(px-bear)))
VV=pd.DataFrame(val).set_index('ticker')
V=V.join(VV[['exp_ret','ud']])
V['buy']=V.call.isin(['Cheap','Fair'])&V.allpass&(V.exp_ret.round(2)>=.10)&(V.ud.round(1)>=1.5)
pd.set_option('display.width',250)
print(V.round(2).to_string()); print(VV.round(2).to_string())
V.to_pickle('V.pkl'); VV.to_pickle('VV.pkl'); D.to_pickle('D.pkl')
print(med.round(1), meds.round(1))
