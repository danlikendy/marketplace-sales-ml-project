"""Category ids arrive as a stringified list. Ids 1–10 are gender/sale markers, not merch."""

from __future__ import annotations

import ast

import numpy as np
import pandas as pd

SALE_MARKERS = frozenset(range(1, 11))


def parse_categories(value) -> list[int]:
    """Turn a cell into a list of int category ids. Garbage → []."""
    if isinstance(value, list):
        raw = value
    elif isinstance(value, tuple):
        raw = list(value)
    elif value is None or (isinstance(value, float) and np.isnan(value)):
        return []
    elif isinstance(value, str):
        try:
            parsed = ast.literal_eval(value)
        except (ValueError, SyntaxError):
            return []
        if parsed is None:
            return []
        raw = parsed if isinstance(parsed, (list, tuple)) else [parsed]
    elif pd.isna(value):
        return []
    else:
        raw = [value]

    out: list[int] = []
    for x in raw:
        if x is None or (isinstance(x, float) and np.isnan(x)):
            continue
        try:
            out.append(int(x))
        except (TypeError, ValueError):
            continue
    return out


def merch_ids(ids: list[int]) -> list[int]:
    """Drop the 1–10 gender/sale markers used as flags in the tree."""
    return [i for i in ids if i not in SALE_MARKERS]
