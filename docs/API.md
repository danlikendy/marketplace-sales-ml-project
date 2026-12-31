# Feature definitions

All dates refer to a single local business calendar.

- [history_on_or_before](../src/cutoff.py) normalizes timestamps and includes the whole scoring day. Missing dates raise an error. The helper `feature_cutoff` returns a candidate from an export end date. It cannot validate the label interval.
- [customer_labels](../src/cutoff.py) keeps only client_id and target, requires unique non-null keys and both binary outcomes.
- [build_purchase_features](../src/purchases.py) counts transaction lines, not orders. Supply amount as quantity times price. Each trailing window of width W includes ages 0 ≤ age < W. Lines per active day uses distinct purchase dates.
- [parse_categories](../src/categories.py) reads a list or a serialized list. [category_summary](../src/purchases.py) counts each merchandise ID once per line. IDs 1–10 are treated as catalog markers.
- [CategoryShares](../src/vocabulary.py) learns the top 15 IDs by line frequency in the current training partition. Smaller IDs win ties. Each share divides matching lines by all customer lines. Shares may sum above one because a line can carry multiple IDs. Missing history yields zeros.
- [build_campaign_context_features](../src/campaign.py) filters both tables first. It sums daily count fields and averages daily unique counts within campaigns. It then averages campaign features across customer events, giving repeated campaigns repeated weight. Daily unique counts do not identify unique users across days.
