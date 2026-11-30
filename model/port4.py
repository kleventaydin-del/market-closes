# Rulebook v1.0 s.5: weights.
# raw = 15% x conviction x theme points x volatility factor; vol factor = median vol of the sleeve's holdings in that theme / stock vol, clipped 0.67-1.5
# normalise; cap 25%/stock, 70%/theme; then risk ceiling: sleeve 1y vol <= 1.3x QQQ, else move weight pro rata from the highest-risk theme
import pandas as pd, numpy as np
from load import *
D=pd.read_pickle('D.pkl'); O=pd.read_pickle('scores.pkl'); VV=pd.read_pickle('VV.pkl')
CONV={'NVDA':1.25,'TSM':1.25,'AVGO':1.0,'AMAT':1.0,'ASM.AS':.75,'MSFT':1.25,'META':.75,'BAB.L':1.0}
H=list(CONV); th=D.loc[H,'theme']; vol=D.loc[H,'vol_1y']
med=vol.groupby(th).transform('median'); vf=(med/vol).clip(.67,1.5)
pts=th.map(O.points)
raw=.15*pd.Series(CONV)*pts*vf; w=raw/raw.sum()
def cap(w):
    for _ in range(20):
        o=w>.25
        if not o.any(): break
        ex=(w[o]-.25).sum(); w[o]=.25; w[~o]+=ex*w[~o]/w[~o].sum()
    return w
w=cap(w)
end=R.index.max(); y1=end-pd.Timedelta(days=365)
r=R[H+['QQQ']][R.index>=y1].dropna(); QV=r.QQQ.std()*np.sqrt(252)
def stats(w):
    C=r[H].cov()*252; v=np.sqrt(w@C@w); rc=w*(C@w)/v
    return v, rc
v,rc=stats(w); it=0
while v>1.3*QV and it<50:
    tr=rc.groupby(th).sum(); top=tr.idxmax()
    m=th==top; w[m]*=.98; w[~m]+=w[m].sum()/.98*.02*w[~m]/w[~m].sum(); v,rc=stats(w); it+=1
pr=(r[H]*w).sum(axis=1); l=(1+pr).cumprod()
res=dict(vol=v,qv=QV,beta=pr.cov(r.QQQ)/r.QQQ.var(),corr=pr.corr(r.QQQ),mdd=(l/l.cummax()-1).min(),
 qmdd=((1+r.QQQ).cumprod()/(1+r.QQQ).cumprod().cummax()-1).min())
riskshare=(rc/v).groupby(th).sum(); capshare=w.groupby(th).sum()
print((w*100).round(1).to_dict()); print('vf',vf.round(2).to_dict())
print({k:round(x,4) for k,x in res.items()}); print('risk',riskshare.round(3).to_dict(),'cap',capshare.round(3).to_dict())
AI=np.array([45,-20,-45,70]); CL=np.array([20,10,-20,-5]); DF=np.array([10,10,-10,5]); p=np.array([.45,.35,.15,.05])
sl=capshare['AI infrastructure']*AI+capshare['Cloud platforms']*CL+capshare.get('Defence',0)*DF
q=np.array([20,-10,-30,25]); L=3; dec=np.exp(-(L*L-L)/2*QV**2)
tq=((1+q/100)**3*dec-1)*100
print('sleeve',sl.round(1),round(p@sl,1),'QQQ',round(p@q,1),'TQQQ',tq.round(0),round(p@tq,1))
ccy=w.groupby(D.loc[H,'currency']).sum(); print(ccy.round(3).to_dict())
exp=sum(w[t]*VV.loc[t].exp_ret for t in H); print('stock exp',round(exp,4))
w.to_pickle('W.pkl'); pd.to_pickle(dict(res=res,risk=riskshare,cap=capshare,sl=sl,tq=tq,vf=vf,ccy=ccy,exp=exp),'RISK.pkl')
