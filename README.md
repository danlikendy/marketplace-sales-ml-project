# Purchase prediction · A 90-day horizon with rare positives

[Interactive study](https://danlikendy.github.io/marketplace-sales-ml-project/) · [Reproduction](#run)

Apparel CRM book: **49 849** clients, purchases + message events + campaign-day totals. Target is a purchase in the next 90 days — **1.93%** positive. Accuracy is free; ranking is the job.


---

## Problem

If you score after the label window you leak. Cutoff in the notebook is **2023-11-18** (max purchase date minus 90 days). Category ids come in as a string list; ids **1–10** are gender/sale markers, not merch.

The historical run used test labels to select the F1 threshold, so its threshold-dependent metrics are optimistic estimates. The revised notebook uses stratified splits for training and tuning (64%), threshold selection (16%) and final scoring (20%). Compare average precision with test prevalence. Because the historical test set has already been examined, use a fresh cohort for independent confirmation.

## Campaign cutoff regression test

The earlier feature builder aggregated daily totals across the entire campaign before joining to filtered messages. A post-cutoff click could therefore change an earlier customer's features. The [builder](src/campaign.py) now filters both tables before aggregation. The [test](tests/test_campaign.py) adds 999 late clicks and a later recipient. Neither may change the snapshot. Run the notebook from the repository root so it can import the tested module.

## What I shipped

| Piece | Choice |
|---|---|
| Target | buy in next 90 days (`0/1`) |
| Features | RFM-style purchases, merch flags, send/open/click, campaign context |
| Leak guard | `date <= cutoff` only |
| Models | LogReg, RF, sklearn GB, CatBoost (`auto_class_weights=Balanced`) |
| Tune | RandomizedSearchCV, 5-fold, scoring ROC-AUC |
| Evaluation | ROC-AUC, average precision, precision, recall and F1 with the threshold frozen before testing |

Re-run with the source data before quoting updated scores.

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
