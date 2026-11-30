Thematic Equities Monthly: model scripts
========================================

Data: ../monthly/market_data_latest.xlsx (written by the GitHub job on the 13th;
override with the MARKET_DATA environment variable). Run every script from this folder.

Order
  stage3.py   theme baskets and component inputs          -> themes.pkl
  model.py    Stage 3 theme scores, buffer 3.60 / 3.40     -> scores.pkl
  stage4.py   valuation calls, trap tests, values (params.py) -> V.pkl, VV.pkl, D.pkl
  sens.py     mechanical P/E check, "2 P/E points lower" test -> SENS.pkl
  port4.py    weights, caps, risk ceiling, TQQQ comparison -> W.pkl, RISK.pkl
  build2.py   HTML report (uses build.py, build_tables.py, cover.py, cover2.py, prof2.py, base_css.txt, RULEBOOK.md)

Month-specific inputs to update each edition: params.py (bear/base/bull adjustments and
target P/Es), conviction in prof2.py (CONV2), narrative in cover.py, cover2.py and prof2.py,
PREV_WEIGHTED in model.py (themes with weight last month), sources list in build2.py.

state/2026-11-18/  the November edition's outputs (pickles and readable CSVs): weights,
conviction, theme scores, valuation checks. Later editions carry their state in the
published report itself.

RULEBOOK.md        rules v1.0 (frozen 18 Nov 2026; next review 17 Feb 2027)
forecast_log.csv   November's valued stocks; later rows are carried in each edition's page
