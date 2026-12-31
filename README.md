# Who will buy in the next 90 days?

[Feature timing study](https://danlikendy.github.io/marketplace-sales-ml-project/) · [Notebook](notebooks/eda_and_training.ipynb) · [Reproduction](docs/RUN.md) · [Feature definitions](docs/API.md)

An apparel retailer wants to rank customers for a campaign. In the historical export, 1.93% of 49,849 customers bought within the target window. At that rate, even a small false positive rate can dominate the contact list. The study traces a synthetic purchase history across the forecast cutoff.

**Evidence status.** The original CSVs are external. The counts above describe the historical export. The revised pipeline has been exercised on synthetic data only. The earlier analysis used test labels to choose the F1 threshold, so its threshold metrics are retired.

## How the evaluation works

1. Freeze activity at the end of 18 November 2023. Confirm with the data provider that labels cover 19 November 2023 through 16 February 2024 before interpreting scores.
2. Join one binary label per customer to purchase lines, message events and campaign totals. Filter both messages and campaign days before aggregation. A 30-day feature includes ages 0 through 29.
3. Split customers into fit (64%), threshold validation (16%) and test (20%) groups. Within each training fold, select the 15 most frequent merchandise IDs and fit preprocessing. Held-out popularity cannot select columns.
4. Compare logistic regression, random forest, gradient boosting and CatBoost by five-fold ROC-AUC. Tune CatBoost as a prespecified candidate. Select the F1 threshold on validation and freeze it before scoring the test group.
5. Report average precision alongside test prevalence, ROC-AUC, precision, recall and F1. F1 gives no price to a wasted contact. For a fixed budget, also evaluate precision at the actual campaign capacity.

The split measures separation among customers at one date. The previously inspected cohort cannot establish future performance. Repeat on an untouched later cohort and use a randomized control group to estimate incremental purchases.

## Run the tests

```bash
python -m pip install numpy pandas scikit-learn pytest
python -m pytest tests -q
```

The tests use synthetic fixtures. See [the run guide](docs/RUN.md) for the original data contract and training steps.

Artem Tsygantsov · [Portfolio](https://tsygantsov.ru/)
