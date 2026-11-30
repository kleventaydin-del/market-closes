from load import *
end=R.index.max(); y1=end-pd.Timedelta(days=365); m6=end-pd.Timedelta(days=182)
ai=basket('AI infrastructure',y1)
q=R['QQQ'][R.index>=y1]
rows=[]
for th in TH:
    b=basket(th,y1).dropna()
    vol=b.std()*np.sqrt(252)
    lvl=(1+b).cumprod(); mdd=(lvl/lvl.cummax()-1).min()
    b6=basket(th,m6); r6=(1+b6).prod()-1; q6=(1+R['QQQ'][R.index>=m6]).prod()-1
    corr=b.corr(ai.reindex(b.index))
    d=S.loc[names(th)]
    rows.append(dict(theme=th,n=len(d),vol=vol,mdd=mdd,rel6m=r6-q6,r6=r6,corr_ai=corr,
        eps_cagr=d.eps_cagr_fy0_fy2.median(),rev_g=d[['rev_growth_fy1','rev_growth_fy2']].mean(axis=1).median(),
        pe2=d.pe_fy2.median(),evs2=d.ev_sales_fy2.median(),rev90=d.eps_rev_90d_fy2.median(),
        nd_ebitda=d.net_debt_to_ebitda.median()))
T=pd.DataFrame(rows).set_index('theme')
T['peg']=T.pe2/(T.eps_cagr*100)
print(T.round(3).T.to_string())
print('QQQ vol',q.std()*np.sqrt(252), 'QQQ 6m',(1+R['QQQ'][R.index>=m6]).prod()-1, 'end',end)
T.to_pickle('themes.pkl')
