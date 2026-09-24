# Changelog

## 1.0.0 — 2026-09-24

Library + write-up around the 90-day purchase ranker.

- Hold-out ROC-AUC **0.760** / F1 **0.136** from the printed test cell (threshold ≈ 0.70).
- Positive rate **1.93%**. Accuracy 0.935 is not a quality claim.
- Untuned CatBoost CV 0.686; tuned CV **0.7272**. Hold-out above CV is one split.
- `src/` category parse and leak cutoff.
- Static GitHub Pages case page.
