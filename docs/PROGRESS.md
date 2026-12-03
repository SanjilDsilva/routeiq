# RouteIQ Progress

**Current Milestone:** Milestone 2 — Baseline (TF-IDF + Logistic Regression)

## Standup
- **Done:**
  - **Milestone 1 complete!**
  - Built and verified the full ETL pipeline in `src/routeiq/etl.py` (`extract_data`, `transform_data`, `load_data`).
  - Fixed `dropna` ordering before `.astype(str)` in `clean(df)` and added `data/` to `.gitignore`.
  - Generated `data/processed/train.parquet` (8,502), `val.parquet` (1,501), and `test.parquet` (3,080).
  - Passed Milestone 1 PR review (stratified splitting, val vs. test, `dropna` edge case, pandas OOM at 50M rows).
- **Blocked:** None.
- **Next:** Start Milestone 2 — build a classical ML baseline (`src/routeiq/baseline.py`) using TF-IDF + Logistic Regression and measure validation accuracy & Macro-F1.

## Session Log
- **2026-12-02 (Session 1):** Project initialized (`uv`, docs). Explored Banking77 dataset and built the Extract step of `src/routeiq/etl.py`.
- **2026-12-02 (Session 2):** Completed Transform & Load steps in `src/routeiq/etl.py`, fixed `dropna` order, updated `.gitignore`, and passed Milestone 1 PR review.
