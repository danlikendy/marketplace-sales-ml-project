"""Category parse and leak cutoff — no model fit."""

import sys
from pathlib import Path

import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src.categories import merch_ids, parse_categories
from src.cutoff import feature_cutoff, history_on_or_before


@pytest.mark.parametrize(
    "raw, expected",
    [
        ("[5562, 4, 28]", [5562, 4, 28]),
        ([18, 27], [18, 27]),
        (None, []),
        ("not-a-list", []),
        ("[1, None, 2]", [1, 2]),
    ],
)
def test_parse_categories(raw, expected):
    assert parse_categories(raw) == expected


def test_merch_ids_drop_sale_markers():
    assert merch_ids([4, 28, 5562, 1]) == [28, 5562]


def test_cutoff_is_max_minus_horizon():
    cut = feature_cutoff("2024-02-16", horizon_days=90)
    assert cut == pd.Timestamp("2023-11-18")


def test_history_drops_post_cutoff_rows():
    df = pd.DataFrame(
        {
            "date": ["2023-11-17", "2023-11-18", "2023-11-19"],
            "client_id": [1, 1, 1],
        }
    )
    hist = history_on_or_before(df, "2023-11-18")
    assert list(hist["date"].astype(str)) == ["2023-11-17", "2023-11-18"]
