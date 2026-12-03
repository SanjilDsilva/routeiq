# RouteIQ Progress

**Current Milestone:** Milestone 3 — PyTorch DistilBERT on Colab + Calibration

## Standup
- **Done:**
  - **Milestone 1 complete!** (`src/routeiq/etl.py`, `data/processed/*.parquet`).
  - **Git & GitHub connected:** Pushed `main` to `https://github.com/SanjilDsilva/routeiq.git`.
  - **Milestone 2 complete!** Built `src/routeiq/baseline.py` (`TF-IDF (1,2)-gram + LogisticRegression`), recorded measured Val (`0.8428` Acc, `0.8339` Macro-F1) and Test (`0.8490` Acc, `0.8478` Macro-F1, `0.3710` Mean Conf, `28.9%` local @ `0.50`, `0.023 ms/ticket`) in `docs/RESULTS.md`.
  - Passed Milestone 2 PR review (baseline purpose, TF-IDF limitations, Precision/Recall/F1/Macro-F1, unseen-word handling).
- **Blocked:** None.
- **Next:** Commit & push Milestone 2, then start **Milestone 3** — fine-tune DistilBERT in PyTorch (on Google Colab GPU) and calibrate confidence scores.

## Session Log
- **2026-12-02 (Session 1):** Project initialized (`uv`, docs). Explored Banking77 dataset and built the Extract step of `src/routeiq/etl.py`.
- **2026-12-02 (Session 2):** Completed Transform & Load steps in `src/routeiq/etl.py`, fixed `dropna` order, updated `.gitignore`, and passed Milestone 1 PR review.
- **2026-12-03 (Session 3):** Connected Git/GitHub, built and evaluated Milestone 2 baseline (`src/routeiq/baseline.py`), logged results to `docs/RESULTS.md`, and mastered Precision/Recall/F1/Macro-F1.
