import pandas as pd
from pandas.testing import assert_frame_equal

from src.campaign import build_campaign_context_features as context


def test_future_events_cannot_change_features():
    days = ["2023-11-17", "2023-11-18", "2023-11-19"]
    messages = pd.DataFrame(dict(date=days, client_id=[1, 1, 2], bulk_campaign_id=[7]*3))
    daily = pd.DataFrame(dict(date=days, bulk_campaign_id=[7]*3,
                              count_click=[2, 3, 999], nunique_open=[4, 8, 1000]))
    result = context(messages, daily, days[1])
    assert_frame_equal(result, context(messages.iloc[:2], daily.iloc[:2], days[1]))
    assert result.to_dict("records") == [
        {"client_id": 1, "camp_ctx_count_click": 5, "camp_ctx_nunique_open": 6}
    ]


def test_no_aggregate_columns():
    messages = pd.DataFrame(dict(date=["2024-01-01"], client_id=[4]))
    daily = pd.DataFrame(dict(bulk_campaign_id=[1]))
    assert list(context(messages, daily, "2024-01-01")["client_id"]) == [4]
