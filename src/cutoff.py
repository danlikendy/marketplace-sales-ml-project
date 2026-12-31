"""Calendar-day boundaries for a single retail snapshot."""

from numbers import Integral

import pandas as pd


def feature_cutoff(max_event, horizon_days: int = 90):
    """Candidate date only. An export's last row cannot establish label timing."""
    if not isinstance(horizon_days, Integral) or horizon_days <= 0:
        raise ValueError("Expected a positive horizon")
    return pd.Timestamp(max_event).normalize() - pd.Timedelta(days=int(horizon_days))


def history_on_or_before(
    df: pd.DataFrame, cutoff, date_col: str = "date"
) -> pd.DataFrame:
    """Include the full scoring day in the export's local calendar."""
    days = pd.to_datetime(df[date_col]).dt.normalize()
    end = pd.Timestamp(cutoff).normalize()
    if days.isna().any() or pd.isna(end):
        raise ValueError("Missing event date or cutoff")
    result = df.loc[days <= end].copy()
    result[date_col] = days.loc[days <= end]
    return result


def customer_labels(target):
    """Only the key and binary label may enter the feature join."""
    labels = target[["client_id", "target"]].copy()
    keys = labels["client_id"]
    if keys.isna().any() or keys.duplicated().any():
        raise ValueError("Expected one non-null row per customer")
    if not labels["target"].isin([0, 1]).all() or labels["target"].nunique() != 2:
        raise ValueError("Expected both binary outcomes")
    return labels
