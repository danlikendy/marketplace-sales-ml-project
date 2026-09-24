# Run

Python 3.10+. From the **repo root**.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest tests/ -q
jupyter notebook notebooks/eda_and_training.ipynb
```

CSVs are **not** in git (too large). Put them next to the notebook search paths: repo root, `datasets/`, or `/datasets/`.

| File | Role |
|---|---|
| `apparel-purchases.csv` | line items |
| `apparel-messages.csv` | send/open/click/… |
| `apparel-target_binary.csv` | buy in next 90 days, 0/1 |
| `full_campaign_daily_event.csv` | campaign-day totals |
| `full_campaign_daily_event_channel.csv` | same, by channel |

The kernel cwd should be the repo root. Features must stop at `feature_cutoff` — the last 90 days are the label.

CatBoost is only in the notebook. Tests do not install it.
