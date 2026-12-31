# Reproduce the analysis

Use Python 3.11 or 3.12 from the repository root.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest tests -q
jupyter notebook notebooks/eda_and_training.ipynb
```

Restart the kernel and run all cells in order. The notebook searches datasets/ under the repository root, the root itself, then /datasets/. Keep the four CSVs together and outside version control.

| File | Required fields |
|---|---|
| apparel-purchases.csv | client_id, date, quantity, price, message_id, category_ids |
| apparel-messages.csv | client_id, date, message_id, event, channel, bulk_campaign_id |
| apparel-target_binary.csv | client_id, target (0 or 1) |
| full_campaign_daily_event.csv | bulk_campaign_id, date, count_* or nunique_* fields |

Use consistent customer keys and a shared local calendar. Verify that campaign totals were available by the scoring date and that labels cover the next 90 complete days. A later export must retain the same cutoff for the same labels. For a new cohort, update the cutoff and labels together.

Seed 42 controls splits and search. The fit partition needs at least five examples per class for stratification. Both held-out sets need both outcomes. Record package versions, export identifiers, cutoff and split sizes with each run. Keep customer records and notebook outputs private. SHAP is optional for interpretation.
