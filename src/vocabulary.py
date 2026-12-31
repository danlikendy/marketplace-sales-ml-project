"""Fold-specific category frequencies for the sklearn column transformer."""

from collections import Counter

import numpy as np
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.utils.validation import check_is_fitted


class CategoryShares(TransformerMixin, BaseEstimator):
    def __init__(self, top_n=15):
        self.top_n = top_n

    def fit(self, X, y=None):
        counts = Counter()
        for row in X["category_counts"]:
            if isinstance(row, dict):
                counts.update(row)
        self.categories_ = sorted(counts, key=lambda key: (-counts[key], key))[
            : self.top_n
        ]
        return self

    def transform(self, X):
        check_is_fitted(self, "categories_")
        values = np.zeros((len(X), len(self.categories_)))
        for i, (row, size) in enumerate(zip(X["category_counts"], X["line_count"])):
            if isinstance(row, dict) and size > 0:
                values[i] = [row.get(key, 0) / size for key in self.categories_]
        return values

    def get_feature_names_out(self, input_features=None):
        check_is_fitted(self, "categories_")
        return np.asarray(
            [f"category_{key}_share" for key in self.categories_], dtype=object
        )
