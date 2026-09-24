"""Keep feature rows on or before the 90-day horizon start. Later rows leak the label."""

from __future__ import annotations

import pandas as pd


def feature_cutoff(max_event, horizon_days: int = 90):
    """Last timestamp that may enter features given a purchase/label window."""
    return pd.Timestamp(max_event) - pd.Timedelta(days=horizon_days)


def history_on_or_before(df: pd.DataFrame, cutoff, date_col: str = "date") -> pd.DataFrame:
    """Slice events that a model is allowed to see."""
    return df.loc[pd.to_datetime(df[date_col]) <= pd.Timestamp(cutoff)].copy()
