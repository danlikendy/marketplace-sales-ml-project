# Who buys in the next 90 days

Apparel CRM book: **49 849** clients, purchases + message events + campaign-day totals. Target is a purchase in the next 90 days — **1.93%** positive. Accuracy is free; ranking is the job.

Live write-up: **[danlikendy.github.io/marketplace-sales-ml-project](https://danlikendy.github.io/marketplace-sales-ml-project/)**

---

## Problem

If you score after the label window you leak. Cutoff in the notebook is **2023-11-18** (max purchase date minus 90 days). Category ids come in as a string list; ids **1–10** are gender/sale markers, not merch.

Default CatBoost CV **lost** to sklearn GradientBoosting (0.686 vs 0.726). After a 12-candidate search, CatBoost CV is **0.7272** — a hair above GB. Hold-out ROC-AUC **0.7596** on one stratified 80/20. I quote the printed test cell, including F1 **0.136** at threshold **0.698**. That is what a 2% class looks like when you actually pick a cutoff.

## What I shipped

| Piece | Choice |
|---|---|
| Target | buy in next 90 days (`0/1`) |
| Features | RFM-style purchases, merch flags, send/open/click, campaign context |
| Leak guard | `date <= cutoff` only |
| Models | LogReg, RF, sklearn GB, CatBoost (`auto_class_weights=Balanced`) |
| Tune | RandomizedSearchCV, 5-fold, scoring ROC-AUC |
| Hold-out (printed) | **ROC-AUC 0.760**, F1 0.136, P 0.092, R 0.266, acc 0.935 |
| CV (tuned CatBoost) | **0.7272** |

Recency, frequency, money, and mail engagement sit at the top of the CatBoost importances / SHAP in that run.

## Run

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pytest tests/ -q
```

Notebook: `notebooks/eda_and_training.ipynb`. CSVs are **not** in git. Drop them in the repo root (or `datasets/` / `/datasets/`) and keep kernel cwd = root.

More: [docs/RUN.md](docs/RUN.md) · [docs/API.md](docs/API.md)

## Layout

```
src/           category parse, 90-day feature cutoff
tests/
notebooks/     join → features → grids → SHAP
```

---

Artem Tsygantsov · [tsygantsov.ru](https://tsygantsov.ru) · MIT
