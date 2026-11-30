from load import *
import json
T=pd.read_pickle('themes.pkl')
QV=0.2122
# ---------- Stage 3 ----------
def b_growth(g): return 5 if g>.30 else 4 if g>.20 else 3 if g>.12 else 2 if g>.05 else 1
def b_peg(p): return 5 if p<.5 else 4 if p<.8 else 3 if p<1.2 else 2 if p<2 else 1
def b_evsg(x): return 5 if x<.2 else 4 if x<.35 else 3 if x<.5 else 2 if x<.8 else 1
def b_vol(r): return 5 if r<1.0 else 4 if r<1.3 else 3 if r<1.6 else 2 if r<2.0 else 1
def b_scen(x): return 5 if x>.4 else 4 if x>=.25 else 3 if x>=.1 else 2 if x>=0 else 1
def rev_pts(r): return 2 if r>.05 else 1 if r>.01 else 0 if r>=-.01 else -1 if r>=-.05 else -2
def mom_pts(m): return 1 if m>.10 else -1 if m<-.10 else 0
SCEN={'AI infrastructure':([.45,.35,.15,.05],[45,-20,-45,70]),
      'Cloud platforms':([.45,.35,.15,.05],[20,10,-20,-5]),
      'Power and grid':([.45,.35,.15,.05],[30,-15,-35,40]),
      'Defence':([.55,.30,.15],[25,-10,-25]),
      'Cybersecurity':([.60,.30,.10],[8,-30,-25])}
W=dict(G=.20,E=.25,S=.15,R=.15,K=.25)
out=[]
for th,r in T.iterrows():
    G=b_growth(r.rev_g if th=='Cybersecurity' else r.eps_cagr)
    if th=='Cybersecurity': E=b_evsg(r.evs2/(r.rev_g*100)); emet=f"EV/S {r.evs2:.1f}x ÷ growth {r.rev_g*100:.0f} = {r.evs2/(r.rev_g*100):.2f}"
    else: E=b_peg(r.peg); emet=f"PEG {r.peg:.2f}"
    p,v=SCEN[th]; ev=float(np.dot(p,v)); worst=min(v); sr=ev/abs(worst); Sc=b_scen(sr)
    rp,mp=rev_pts(r.rev90),mom_pts(r.rel6m); Rv=int(np.clip(3+rp+mp,1,5))
    K=b_vol(r.vol/QV)
    tot=G*W['G']+E*W['E']+Sc*W['S']+Rv*W['R']+K*W['K']
    score=3 if tot>=4.5 else 2 if tot>=4 else 1 if tot>=3.5 else 0 if tot>=2.5 else -1 if tot>=2 else -2 if tot>=1.5 else -3
    div=1.2 if r.corr_ai<.5 else .8 if r.corr_ai>.8 else 1.0
    if th=='AI infrastructure': div=1.0
    out.append(dict(theme=th,G=G,E=E,S=Sc,R=Rv,K=K,total=tot,score=score,dv=div,emet=emet,ev=ev,worst=worst,sr=sr,rp=rp,mp=mp,volratio=r.vol/QV))
O=pd.DataFrame(out).set_index('theme')
O['points']=np.where(O.score>0,O.score*O.dv,0)
budget=1/len(O); pool=budget*(O.score>0).sum()
O['weight']=np.where(O.points>0,O.points/O.points.sum()*pool,0)
qqq_theme=budget*(O.score<=0).sum()
print(O.round(3).to_string()); print('QQQ from themes',qqq_theme)
O.to_pickle('scores.pkl')
# Rulebook v1.0 s.3: buffer. A theme not weighted last month needs total >= 3.6 to get weight;
# a theme already weighted keeps weight until total falls below 3.4. Between those, last month's status holds.
PREV_WEIGHTED={'AI infrastructure','Cloud platforms'}   # Edition 1 allocation (18 Nov 2026, first publish)
O["weighted"]=[(round(r.total,2)>=3.6) or (th in PREV_WEIGHTED and round(r.total,2)>=3.4) for th,r in O.iterrows()]
O['points']=np.where(O.weighted,np.maximum(O.score,1)*O.dv,0)
O.to_pickle('scores.pkl'); print(O[['total','score','weighted','points']])
