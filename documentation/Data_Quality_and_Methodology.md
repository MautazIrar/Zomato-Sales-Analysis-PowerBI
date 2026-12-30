# Data quality, analytical methodology and limitations

## Documented analytical approach

1. Analyze transaction data across October 2017–June 2020 using the order, customer, restaurant and calendar concepts described in the presentation.
2. Apply the documented valid positive-sales scope for KPI calculation.
3. Compare monthly revenue and order counts, with AOV as a complementary metric.
4. Rank cities and named restaurants by observed revenue; examine restaurant order volumes.
5. Segment revenue by age, gender, occupation and repeat-customer status.
6. Translate observed patterns into business recommendations.

## Documented quality controls

| Issue | Documented treatment / interpretation |
| --- | --- |
| 1,611 nonpositive sales rows | Excluded from KPI calculations. |
| 1,617 orders without matching restaurant | Disclosed as a model-quality exception; named restaurant rankings are incomplete. |
| Missing explicit order identifier | Treat each source order row as one order; confirm grain before using as transaction-level truth. |
| Partial coverage in 2017 and 2020 | Do not compare them as complete calendar years. |
| City naming | Dashboard uses Clean City; specific cleaning rules are not supplied. |
| Very large restaurant detail values | Values visible in the dashboard should be checked against original data; no unsupported correction was performed. |

No claim is made that the data has been independently audited or that missing or large values were corrected.

## Next steps for reproducibility

Obtain the original PBIX and authorized datasets. Inspect source transformation steps, validate joins and row grain, confirm metric definitions, and reconcile dashboard totals against a reproducible query or spreadsheet. Validate the unusually large transaction rows, repeat customer rules, and restaurant detail table scope.

Sources: [final report](../reports/Zomato_Sales_Analysis_Final_Report.pdf), pages 3–6; [dashboard export](../dashboard/Dashboard_Export.pdf), pages 1–3; [presentation](../reports/Zomato_Sales_Analysis_Final_Presentation.pptx), slides 2–8.
