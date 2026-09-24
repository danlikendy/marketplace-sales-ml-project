# API

## `parse_categories(value) -> list[int]`

Accepts a Python list or a string like `"[5562, 4, 28]"`. Invalid input is `[]`.

## `merch_ids(ids) -> list[int]`

Drops ids `1…10` (gender / sale markers in this catalog tree).

## `feature_cutoff(max_event, horizon_days=90)`

`max_event − horizon`. Printed notebook cutoff: **2023-11-18** (max purchase date 2024-02-16).

## `history_on_or_before(df, cutoff, date_col="date")`

Rows with `date <= cutoff`. Everything after that is in the label window.
