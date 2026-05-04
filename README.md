# Marketplace Sales ML Project

ML-based system for predicting customer purchase probability within the next 90 days for an apparel e-commerce marketplace

## Goal

- **Binary classification model** — predict whether a client will make a purchase within the next 90 days
- **Feature engineering** — from purchase history, marketing campaigns and aggregated daily campaign statistics
- **ROC-AUC optimization** — maximize the target metric and validate on a hold-out set

## Repository structure

```
.
├── notebook.ipynb                          # Full pipeline: EDA, feature engineering, modeling, tuning, testing
├── apparel-purchases.csv                   # Purchase history per client and product
├── apparel-messages.csv                    # Marketing message events per client
├── apparel-target_binary.csv               # Target: purchase in the next 90 days (0/1)
├── full_campaign_daily_event.csv           # Daily aggregates of campaign events
├── full_campaign_daily_event_channel.csv   # Daily aggregates of campaign events by channel
├── requirements.txt                        # Python dependencies
└── README.md
```

## Requirements

- Python 3.10+
- Dependencies: see `requirements.txt`

## Setup and run

```bash
# Clone and enter project
git clone https://github.com/danlikendy/marketplace-sales-ml-project.git
cd marketplace-sales-ml-project

# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run notebook (Jupyter)
jupyter notebook notebook.ipynb
```

Data files (`apparel-purchases.csv`, `apparel-messages.csv`, `apparel-target_binary.csv`, `full_campaign_daily_event.csv`, `full_campaign_daily_event_channel.csv`) must be in the project root or in `/datasets/` (notebook checks both)

## Methods

| Area            | Tools / approach                                                        |
|-----------------|--------------------------------------------------------------------------|
| Data            | pandas, numpy                                                           |
| Visualization   | matplotlib, seaborn                                                     |
| Feature eng.    | RFM-style aggregates, category-tree parsing, campaign-event funnels      |
| Models          | LogisticRegression, RandomForestClassifier, GradientBoostingClassifier, CatBoostClassifier |
| Preprocessing   | ColumnTransformer, Pipeline, StandardScaler, OneHotEncoder              |
| Tuning          | GridSearchCV / RandomizedSearchCV, StratifiedKFold cross-validation     |
| Explainability  | Feature importances, SHAP                                               |
| Metrics         | ROC-AUC (primary), F1-score, accuracy, precision, recall                |

## Success criteria

- Best model: **ROC-AUC ≥ 0.75** on the hold-out test set
- Stable cross-validation results and reproducible pipeline
- Clear, interpretable feature contributions for the marketing team

## Results

| Model | CV ROC-AUC |
|-------|------------|
| LogisticRegression | 0.7249 ± 0.0268 |
| RandomForest | 0.6791 ± 0.0216 |
| GradientBoosting | 0.7259 ± 0.0207 |
| CatBoost (tuned) | **0.7272** |

Final hold-out test: **ROC-AUC = 0.7596**, with optimal F1 threshold ≈ 0.70.
