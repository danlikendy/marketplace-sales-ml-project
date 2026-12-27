"""Aggregate campaign context from events observable by the scoring date."""
import pandas as pd

from .cutoff import history_on_or_before


def build_campaign_context_features(messages, daily, cutoff):
    history = history_on_or_before(messages, cutoff)
    clients = history[["client_id"]].drop_duplicates()
    key = "bulk_campaign_id"
    aggregations = {
        c: "sum" if c.startswith("count_") else "mean"
        for c in daily.columns if c.startswith(("count_", "nunique_"))
    }
    if key not in daily or not aggregations:
        return clients
    snapshot = history_on_or_before(daily, cutoff)
    totals = snapshot.groupby(key, as_index=False).agg(aggregations)
    # Preserve the original event weighting, even for repeated campaigns.
    enriched = history[["client_id", key]].merge(
        totals, on=key, how="left", validate="many_to_one"
    )
    return (enriched.groupby("client_id")[list(aggregations)].mean()
            .add_prefix("camp_ctx_").reset_index())
