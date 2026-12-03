# RouteIQ Decisions

> One short entry per key architectural or engineering choice: what we chose, the alternative, and why.

## 1. Use `uv` with `pyproject.toml` and `uv.lock`
- **Choice:** Manage Python environment and dependencies with `uv`.
- **Alternative:** `python -m venv` + `pip` + `requirements.txt`.
- **Why:** Much faster installs and deterministic lockfile (`uv.lock`) for reproducible Docker builds and CI/CD later.

## 2. Stratified 85/15 Train/Validation Split (Keep Test Untouched)
- **Choice:** Split `train` (10,003 rows) into 85% train / 15% validation using `stratify=label`, and keep `test` (3,080 rows) untouched.
- **Alternative:** Random (non-stratified) split or tuning directly on the test set.
- **Why:** Banking77 has class imbalance (`35` to `187` rows per category), so stratification preserves all 77 class proportions; keeping `test` separate prevents data leakage.

## 3. Store Processed Splits as Parquet with pandas (Not PySpark)
- **Choice:** Process Banking77 in-memory with `pandas` and save `train/val/test.parquet`.
- **Alternative:** PySpark + CSV.
- **Why:** Banking77 is 13,083 rows (~2 MB), where `pandas` runs in milliseconds without JVM/cluster overhead; Parquet preserves types, compresses well, and is the standard format if we ever scale to Spark/DuckDB.

## 4. Evaluate with Macro-F1 + Confidence Calibration (Not Accuracy Alone)
- **Choice:** Benchmark models using Accuracy, Macro-F1, and routing coverage/accuracy at confidence thresholds.
- **Alternative:** Plain accuracy only.
- **Why:** Banking77 has 5.3× class imbalance (`35`–`187` rows), so Macro-F1 weights rare categories equally; tracking confidence revealed the TF-IDF baseline is severely under-confident (`0.3710` mean confidence despite `84.90%` test accuracy), motivating DistilBERT + calibration in Milestone 3.
