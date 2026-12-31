"""Customer-level features from transaction lines."""

from collections import Counter

import pandas as pd

from .categories import SALE_MARKERS
from .cutoff import history_on_or_before


def build_purchase_features(df: pd.DataFrame, ref_date: pd.Timestamp) -> pd.DataFrame:
    ref_date = pd.Timestamp(ref_date).normalize()
    df = history_on_or_before(df, ref_date)
    df["days_to_ref"] = (ref_date - df["date"]).dt.days

    agg = (
        df.groupby("client_id")
        .agg(
            line_count=("date", "count"),
            purchases_unique_days=("date", "nunique"),
            first_purchase_days=("days_to_ref", "max"),
            last_purchase_days=("days_to_ref", "min"),
            total_amount=("amount", "sum"),
            mean_amount=("amount", "mean"),
            median_amount=("amount", "median"),
            std_amount=("amount", "std"),
            max_amount=("amount", "max"),
            total_quantity=("quantity", "sum"),
            mean_price=("price", "mean"),
            max_price=("price", "max"),
            unique_messages=("message_id", "nunique"),
        )
        .reset_index()
    )

    agg["active_period_days"] = (
        agg["first_purchase_days"] - agg["last_purchase_days"]
    ).clip(lower=0)
    agg["lines_per_active_day"] = agg["line_count"] / agg["purchases_unique_days"]
    agg["from_message_share"] = (
        df.assign(has_msg=df["message_id"].notna())
        .groupby("client_id")["has_msg"]
        .mean()
        .reindex(agg["client_id"])
        .values
    )

    for days in (30, 90, 180):
        recent = df.loc[df["days_to_ref"] < days]
        summary = recent.groupby("client_id").agg(
            **{
                f"lines_{days}d": ("date", "count"),
                f"amount_{days}d": ("amount", "sum"),
            }
        )
        agg = agg.join(summary.fillna(0), on="client_id")
        for column in summary:
            agg[column] = agg[column].fillna(0)
    return agg


def category_summary(history):
    """Keep counts per customer so vocabulary selection can run inside CV."""
    data = history[["client_id", "category_ids"]].copy()
    data["size"] = data.category_ids.map(len)
    data["marker"] = data.category_ids.map(
        lambda ids: bool(SALE_MARKERS.intersection(ids))
    )
    return data.groupby("client_id", as_index=False).agg(
        avg_n_categories=("size", "mean"),
        max_n_categories=("size", "max"),
        marker_share=("marker", "mean"),
        category_counts=(
            "category_ids",
            lambda rows: dict(
                Counter(item for ids in rows for item in set(ids) - SALE_MARKERS)
            ),
        ),
    )
