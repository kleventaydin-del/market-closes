import pandas as pd, numpy as np
import os
# Data file: the monthly pull in this repo (monthly/market_data_latest.xlsx); override with MARKET_DATA
F=os.environ.get("MARKET_DATA", os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","monthly","market_data_latest.xlsx"))
X=pd.read_excel(F,sheet_name=None)
S=X['summary'].set_index('ticker')
P=X['prices'].set_index('date'); P.index=pd.to_datetime(P.index)
P=P.sort_index().ffill(limit=3)
R=P.pct_change(fill_method=None)
TH={'AI infrastructure':'ai','Cloud platforms':'cl','Power and grid':'pw','Defence':'df','Cybersecurity':'cy'}
# Rulebook v1.0 s.2: theme membership = assigned theme, market cap >= $5bn, >= 6 analysts, >= 250 days of prices
NOBS=R.notna().sum()
def eligible(t):
    s=S.loc[t]
    return (s.market_cap_usd>=5e9) and (s.analysts_fy1>=6) and (NOBS.get(t,0)>=250)
def names(theme,all_=False):
    ix=S.index[S.theme==theme].tolist()
    return ix if all_ else [t for t in ix if eligible(t)]
def basket(theme, start=None):
    r=R[names(theme)]
    if start is not None: r=r[r.index>=start]
    return r.mean(axis=1,skipna=True)
