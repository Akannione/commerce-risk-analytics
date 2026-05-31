# Week 2 — From notebook to portfolio product

Week 2 converts Week 1’s analysis into a **reproducible analytics product** with:
- executive-friendly narrative
- repeatable exports (tables/figures/summary)
- clean repo structure + clear “how to run”
- dashboard-ready datasets + KPI definitions

## Week 2 deliverables (Definition of Done)

### A) Executive-friendly outputs
- `reports/executive_summary.md` (1-page, skimmable)
- `docs/metrics.md` (metric definitions, formulas, caveats)
- `docs/decision_log.md` (assumptions + what you would validate in real life)

### B) Reproducible analytics workflow
- `python -m src.pipelines.week2` runs end-to-end and produces:
  - `reports/metrics/*.csv` (model + slice metrics)
  - `reports/tables/*.csv` (operational slices + KPI tables)
  - `reports/figures/*.png` (standard plot set)
  - `reports/executive_summary.md`
  - `reports/exports/olist_dashboard_extract.csv`

### C) Recruiter-ready repo
- README rewritten to: problem → approach → results → how to run → artifacts
- Folder structure reflects a real analytics team workflow (src / docs / reports)
- No stray files (`.DS_Store`, `.idea`, `Untitled.ipynb`) tracked

### D) Dashboard-ready layer
- A single “dashboard extract” table saved to `reports/exports/`:
  - `olist_dashboard_extract.parquet` (or `.csv` if needed)

## Week 2 principles (keep it real-world)
- Prefer **operational analytics** and business interpretation over model tweaks.
- Avoid “model zoo”. Keep 1–2 models, but sharpen evaluation + story.
- Explicitly document **leakage avoidance** and what’s known at prediction time.
- Make outputs **repeatable** (scripts) and **presentable** (consistent visuals).

## Suggested schedule (5 days)

### Day 1: Professionalize repo + story frame
- Clean folder structure, README outline, docs stubs
- Create pipeline runner (exports in consistent locations)

### Day 2: Metrics + evaluation upgrade (without complexity)
- Add PR-AUC + calibration check + confusion matrix at business threshold
- Add “cost of late delivery” framing (simple expected value)

### Day 3: Operational analytics depth
- Convert Week 1 slices into standardized tables + consistent charts
- Add 1–2 “actionable” slices:
  - top delay contributors by seller/customer state pair
  - late-delivery rate by promised lead time bucket

### Day 4: Dashboard package
- Create dashboard extract + KPI dictionary + dashboard wireframe

## Exact execution order (Week 2 implementation sequence)
1) Update/verify raw → processed Parquet via `src/ingest/*`
2) Build modeling dataset (`src/steps/olist_modeling_dataset.py`)
3) Train + evaluate models (`src/steps/train_late_delivery_models.py`)
4) Export operational slices (`src/steps/operational_slices.py`)
5) Export dashboard extract (`src/steps/dashboard_extract.py`)
6) Render standard figures (`src/steps/figures.py`)
7) Write executive summary (`src/steps/executive_summary.py`)
8) Build Tableau Public dashboard from `reports/exports/*`
9) Polish README + pin artifacts for GitHub

### Day 5: Portfolio polish
- Executive summary + README final + screenshots + LinkedIn-ready visuals
