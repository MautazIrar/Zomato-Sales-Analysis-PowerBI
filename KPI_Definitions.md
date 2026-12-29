# KPI definitions and calculation intent

This is a **documentation-only summary**, based on the submitted dashboard and presentation. It does not claim to reproduce the original DAX or filter context.

| KPI | Business definition / intended calculation | Reported result |
| --- | --- | ---: |
| INR Revenue | Total valid positive sales, in Indian rupees | ₹987M |
| INR Orders | Count of valid order rows (one row treated as one order) | 149K |
| INR Quantity Sold | Quantity associated with reported valid sales | 2M |
| INR Active Customers | Distinct customers associated with valid sales | 78K |
| INR Average Order Value | Valid revenue divided by valid order-row count | ₹6.6K |
| Repeat customer revenue | Revenue attributed by the dashboard to repeat customers | ₹770M |
| One-time customer revenue | Revenue attributed by the dashboard to one-time customers | ₹217M |

The exact repeat-customer threshold, time window, customer identifier, and DAX filter behavior need verification in the original PBIX. Do not infer that classification changes within every slicer context.

## Derived observations

- Repeat revenue share: 770 / 987 ≈ 78%.
- Under-25 revenue share: 552 / 987 ≈ 56%.
- Student revenue share: 528 / 987 ≈ 54%.
- Top-four city revenue share: 347 / 987 ≈ 35%.
- Valid order rows per active customer: 149K / 78K ≈ 1.9.

Ratios are based on rounded dashboard values.

## DAX source status

The actual DAX code is not present in the supplied artifacts. Once the original .pbix is retrieved, export or document the exact measures, calculated columns, and their filter behavior here. Do not substitute hypothetical expressions and represent them as original project code.

Sources: [dashboard export](../dashboard/Dashboard_Export.pdf) and [presentation](../reports/Zomato_Sales_Analysis_Final_Presentation.pptx).
