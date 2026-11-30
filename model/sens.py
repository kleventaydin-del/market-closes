# Rulebook s.4: mechanical P/E check and the "2 P/E points lower" robustness test. Writes SENS.pkl
from load import *
from params import P_
D=pd.read_pickle('D.pkl'); V=pd.read_pickle('V.pkl'); VV=pd.read_pickle('VV.pkl')
PEAK={'MU','000660.KS','005930.KS'}
G=D.eps_cagr_fy0_fy2
rows=[]
for t,(ba,bp,ea,ep,ua,up) in P_.items():
    th=D.loc[t,'theme']
    peers=D[(D.theme==th)&(~D.index.isin(PEAK))]
    mech=peers.pe_fy2.median()*np.clip(np.sqrt(G[t]/peers.eps_cagr_fy0_fy2.median()),.8,1.2) if G[t]>0 else np.nan
    e=D.loc[t,'eps2']; px=D.loc[t,'price']
    bear,base,bull=e*ea*(ep-2),e*ba*(bp-2),e*ua*(up-2)
    rows.append(dict(t=t,theme=th,ours=bp,mech=mech,dev=bp/mech-1,exp=VV.loc[t,'exp_ret'],
        exp_m2=(.25*bear+.5*base+.25*bull)/px-1,ud=VV.loc[t,'ud'],ud_m2=(bull-px)/(px-bear),buy=V.loc[t,'buy']))
SENS=pd.DataFrame(rows).set_index('t'); SENS.to_pickle('SENS.pkl'); print(SENS.round(2).to_string())
