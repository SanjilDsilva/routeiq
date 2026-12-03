# RouteIQ Results

> Every number here must come from an actual measured run. Never invent numbers.

## Milestone 2 — Baseline (`TF-IDF (1,2)-gram, max_features=20000 + LogisticRegression`)
Measured via `uv run python src/routeiq/baseline.py` on `data/processed/`:

| Split | Rows | Accuracy | Macro-F1 | Mean Conf | Latency (ms/ticket) | Local @ 0.50 | Local Acc @ 0.50 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Val | 1,501 | 0.8428 | 0.8339 | 0.3714 | 0.023 | 29.1% | 0.9794 |
| Test | 3,080 | 0.8490 | 0.8478 | 0.3710 | 0.023 | 28.9% | 0.9888 |
