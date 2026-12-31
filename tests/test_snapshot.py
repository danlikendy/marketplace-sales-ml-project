"""Synthetic customer histories. No retail export required."""

import pandas as pd
import pytest

from src.cutoff import customer_labels, history_on_or_before
from src.purchases import build_purchase_features, category_summary


@pytest.mark.parametrize("days", [30, 90, 180])
def test_exact_window_and_future_invariance(days):
    cutoff = pd.Timestamp("2023-11-18")
    lines = pd.DataFrame(
        {
            "client_id": "a",
            "date": [
                cutoff + pd.Timedelta(hours=23),
                cutoff - pd.Timedelta(days=days - 1),
                cutoff - pd.Timedelta(days=days),
                cutoff + pd.Timedelta(days=1),
            ],
            "amount": [1, 2, 4, 8],
            "price": [1, 2, 4, 8],
            "quantity": 1,
            "message_id": None,
        }
    )
    features = build_purchase_features(lines, cutoff)
    pd.testing.assert_frame_equal(
        features, build_purchase_features(lines.iloc[:-1], cutoff)
    )
    assert features.loc[0, f"lines_{days}d"] == 2
    assert features.loc[0, f"amount_{days}d"] == 3
    assert features.loc[0, "line_count"] == 3


def test_missing_dates_fail_closed():
    with pytest.raises(ValueError):
        history_on_or_before(pd.DataFrame({"date": [None]}), "2023-11-18")


@pytest.mark.parametrize(
    "ids,labels", [([1, 1], [0, 1]), ([1, None], [0, 1]), ([1, 2], [0, 2])]
)
def test_invalid_labels(ids, labels):
    with pytest.raises(ValueError):
        customer_labels(pd.DataFrame({"client_id": ids, "target": labels}))


def test_target_metadata_never_becomes_a_predictor():
    frame = pd.DataFrame(
        {"client_id": [1, 2], "target": [0, 1], "future_spend": [0, 100]}
    )
    assert list(customer_labels(frame)) == ["client_id", "target"]


def test_unique_merchandise_per_line():
    frame = pd.DataFrame(
        {"client_id": ["a", "a"], "category_ids": [[1, 44, 44], [2, 77]]}
    )
    assert category_summary(frame).loc[0, "category_counts"] == {44: 1, 77: 1}


def test_held_out_customers_cannot_change_vocabulary():
    pytest.importorskip("sklearn")
    from src.vocabulary import CategoryShares

    fit = pd.DataFrame({"category_counts": [{77: 1, 44: 1}], "line_count": [2]})
    other = pd.DataFrame(
        {"category_counts": [{90: 99, 44: 1}, None], "line_count": [100, 0]}
    )
    model = CategoryShares(top_n=1).fit(fit)
    assert model.transform(other).tolist() == [[0.01], [0.0]]
    assert model.get_feature_names_out().tolist() == ["category_44_share"]
