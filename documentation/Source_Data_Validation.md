# Independent source-data validation

The five CSVs were inspected after the original portfolio package was created. The reproducible Python script in [analysis](../analysis/validate.py) is new supplementary work, not original submitted DAX or Power Query code.

## Reconciliation

Validation defines an INR order as one row with a positive sales amount and normalized currency INR. This explicit test removes two USD rows rather than treating them as rupees. The original dashboard logic cannot be confirmed without the PBIX.

| Metric | Original dashboard | Source validation |
| --- | ---: | ---: |
| Revenue | ₹987M | ₹986,564,268 |
| Order rows | 149K | 148,668 |
| Quantity sold | 2M | 2,431,444 |
| Active customers | 78K | 77,584 |
| AOV | ₹6.6K | ₹6,636.02 |
| Nonpositive sales rows (all currencies) | 1,611 | 1,611 |
| Unmatched restaurant rows (all currencies) | 1,617 | 1,617 |
| Repeat customer revenue | ₹770M | ₹769,912,912 |
| Under-25 revenue | ₹552M | ₹551,611,917 |
| Student revenue | ₹528M | ₹527,755,741 |

The headline values agree at dashboard display precision. Repeat revenue is independently calculated by classifying customers with more than one valid INR order row over the full dataset as repeat customers. This matches the displayed value when rounded; slicer-dependent classification is not verified.

The validation also reproduces January 2018 peak revenue (₹42,521,659, 5,241 rows) and June 2018 peak order volume (5,494 rows, ₹34,925,537 revenue).

## Exceptions and follow-up

- Raw currency labels include 150,000 rows with a literal backslash-r suffix, 279 plain INR rows and two USD rows. A positive-sales-only calculation across currencies would total 148,670 rows and 986,565,018 in mixed units. Normalize currency and exclude or convert foreign currency explicitly.
- Of 1,617 unmatched restaurant rows across the full dataset, 1,607 remain in the valid INR subset.
- 15 valid INR order rows have sales of at least ₹1 million. Review transaction grain, quantities and source records before making operational decisions.
- menu.csv has 1,179,936 rows but 1,048,575 distinct menu IDs. Do not assume menu_id is a unique primary key.
- Some restaurant order rankings differ slightly from the original export. For example, the positive-INR name-based join gives Pizza Hut 318 order rows, whereas the dashboard reports 321. Reconcile original model filters, join behavior and cleaning when the PBIX is available. No original dashboard values were overwritten.
- Raw city labels include locality and city combinations. Original Clean City logic is not supplied, so city rankings are not independently reproduced.
- Never publish raw users.csv; it contains email and password fields. Do not publish the restaurant, food, menu or orders raw files without permission and privacy review, either.

See [validation_summary.csv](../data/aggregates/validation_summary.csv) and [monthly_sales.csv](../data/aggregates/monthly_sales.csv).
