# Week 1 (May 11–May 17, 2026) — Day-by-day checklist

Target by end of Week 1:
- Olist data loaded + basic data dictionary started
- DS target defined: `late_delivery`
- Baseline model trained + metrics exported to `reports/`
- 1 Tableau Public dashboard draft (screenshot is fine)

## Day 1 — Mon May 11: Environment + repo setup (today)
- Activate venv: `.venv` (already created in this repo)
- Install deps: `pip install -r requirements.txt`
- Create local folders:
  - `data/raw/olist/`
  - `data/raw/paysim/`
- Download datasets and place the CSVs:
  - Olist: put **all** Olist CSVs in `data/raw/olist/`
  - PaySim: put the PaySim CSV in `data/raw/paysim/`
- Run ingestion:
  - `python -m src.ingest.olist`
  - `python -m src.ingest.paysim`

Definition of done:
- `data/processed/olist/*.parquet` exists
- `data/processed/paysim/*.parquet` exists

## Day 2 — Tue May 12: Olist EDA + joins + target definition
- Open `notebooks/01_eda_olist.ipynb`
- Validate keys/joins and document in `docs/data_dictionary/olist.md` (create this file)
- Define DS target:
  - `late_delivery = delivered_customer_date > estimated_delivery_date`
- Choose a time split strategy (recommendation):
  - train: earlier months
  - test: later months (time-based split)

Definition of done:
- Target column definition written in `docs/data_dictionary/olist.md`
- Row counts for major joins recorded

## Day 3 — Wed May 13: Baseline model + baseline metrics
- Build a simple baseline dataset at order-level:
  - select features that exist at (or before) ship time
- Train baseline model (logistic regression)
- Export:
  - `reports/late_delivery_baseline_metrics.csv`
  - 1–2 figures to `reports/figures/` (create folder locally; it’s gitignored)

Definition of done:
- You can state baseline precision/recall (and PR-AUC if computed)

## Day 4 — Thu May 14: Feature engineering + error slices
- Add features (safe and interpretable):
  - item_count, total_payment_value, freight_ratio
  - seller_state, customer_state
  - purchase weekday/hour buckets
- Error analysis slices:
  - by state
  - by payment type
  - by price band

Definition of done:
- `reports/late_delivery_error_slices.csv`

## Day 5 — Fri May 15: DuckDB warehouse foundation
- Create DuckDB database file (local): `warehouse/duckdb/commerce.duckdb`
- Load Parquet into DuckDB tables
- Write a short `docs/architecture/warehouse_notes.md` (create it)

Definition of done:
- `commerce.duckdb` exists locally and can query orders

## Day 6 — Sat May 16: dbt skeleton + staging models
- Initialize dbt project under `dbt/` (DuckDB adapter)
- Create 3–5 `stg_` models (orders, order_items, payments, customers, sellers)

Definition of done:
- `dbt run` builds staging models locally

## Day 7 — Sun May 17: Tableau Public draft dashboard
- Export a clean “dashboard table” (CSV or Parquet) from DuckDB/dbt
- Build Tableau Public dashboard v0:
  - on-time rate
  - avg delivery delay
  - revenue / AOV
  - filter by state and time
- Save screenshots in `dashboards/tableau/screenshots/` (create this folder)

Definition of done:
- Tableau Public link or screenshots + 5 KPI definitions written in `docs/data_dictionary/metrics.md`

