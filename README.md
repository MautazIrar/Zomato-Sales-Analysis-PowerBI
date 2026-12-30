# Zomato Sales Analysis | Power BI

![Power BI](https://img.shields.io/badge/Power%20BI-F2C811?style=flat-square&logo=powerbi&logoColor=black) ![DAX](https://img.shields.io/badge/DAX-E5B600?style=flat-square)

**Primary analytics tool:** Power BI (DAX, interactive dashboards)

**Mautaz Irar** · TripleTen Business Intelligence Analytics capstone  
**Analysis period:** October 2017 – June 2020

A sales and customer analytics case study examining revenue trends, order activity, geographic concentration, customer segments, and restaurant performance. Built in Power BI to translate transaction data into decision-ready business insights.

[Interactive Power BI report](https://app.powerbi.com/links/m9vCBgWa-C?ctid=d67e5453-732f-4adc-94a4-4888f2d97d5d&pbi_source=linkShare) · [Dashboard PDF](dashboard/Dashboard_Export.pdf) · [Final report](reports/Zomato_Sales_Analysis_Final_Report.pdf) · [Presentation](reports/Zomato_Sales_Analysis_Final_Presentation.pptx)

> The Power BI link may require authentication or organization-specific permissions; public access has not been verified. The PDF and screenshots provide an offline alternative.

![Executive sales overview showing revenue, orders, quantity, active customers, average order value and city rankings](images/Executive_Sales_Overview.png)

## Business questions

- How did revenue and order volume change over time?
- Did transaction volume or average order value explain the revenue trend?
- Which cities and restaurant partners contributed most to sales?
- Which customer segments drove revenue, and where could retention efforts be focused?

## Executive KPIs

| Metric | Reported result |
| --- | ---: |
| Valid positive-sales revenue | ₹987M |
| Valid order rows | 149K |
| Quantity sold | 2M |
| Active customers | 78K |
| Average order value (AOV) | ₹6.6K |

Values are rounded as displayed in the dashboard. The source lacks an order identifier, so one transaction row is treated as one order.

## Tools and analytical approach

- **Power BI** — interactive dashboards, synced Year and Clean City slicers, ranking visuals and tables.
- **DAX** — sales, order, quantity, customer, and average order value KPI logic.
- **Data modeling** — orders, customers, restaurants and date-based analysis.
- **Data quality** — excluded nonpositive sales from KPI calculations; tracked unmatched restaurant records; flagged partial-year coverage.
- **Business analysis** — trend comparison, revenue concentration, customer segmentation and recommendations.

The five original CSVs have now been inspected privately. Exact DAX expressions, Power Query transformations and relationship settings are still not recoverable from the supplied exports. See [KPI definitions](documentation/KPI_Definitions.md), [data quality and methodology](documentation/Data_Quality_and_Methodology.md), and the [conceptual data model](documentation/Data_Model.md).

## Dashboard walkthrough

### 1. Executive sales overview

The executive view summarizes the KPI values, monthly revenue and order trends, and the highest-revenue cities. Revenue and order volume fell after the 2018 peak period.

### 2. Customer analysis

![Customer analysis showing revenue by age, occupation, gender and repeat status](images/Customer_Analysis.png)

- Repeat customers contributed approximately **₹770M (78%)** of revenue.
- Customers under 25 contributed approximately **₹552M (56%)**.
- Students accounted for approximately **₹528M (54%)**.

These are overlapping customer dimensions, not mutually exclusive categories.

### 3. Restaurant performance

![Restaurant performance showing revenue and order rankings and partner detail](images/Restaurant_Performance.png)

Domino's Pizza led named restaurant revenue at approximately ₹5.0M and order volume at 435 orders. The top ten named restaurants together generated about ₹20.4M, or roughly 2% of total reported revenue, suggesting limited concentration among the displayed leaders.

[View original consolidated dashboard screenshot](images/Original_Dashboard_Screenshot.webp).

## Key findings

| Finding | Business implication |
| --- | --- |
| January 2018 revenue peaked at ₹42.52M from 5,241 orders; June 2018 order volume peaked at 5,494 orders with ₹34.93M revenue. | Monitor order count and AOV together, rather than assuming volume alone drives revenue. |
| Revenue fell 46.9% and orders fell 35.5% between January 2018 and December 2019. | Investigate declining order activity and transaction value across cities and partners. |
| Delhi (₹106M), Bangalore (₹93M), Ahmedabad (₹76M) and Pune (₹72M) generated approximately ₹347M, or 35% of total revenue. | Protect core markets and test growth opportunities in the next tier. |
| Repeat customers generated about 78% of revenue. | Test loyalty and re-engagement initiatives to strengthen retention. |

## Recommendations

1. **Recover order volume and AOV:** investigate drivers by month and city; test bundles, minimum-order incentives and premium add-ons.
2. **Retain repeat customers:** test loyalty and re-engagement campaigns; monitor repeat revenue share and orders per customer.
3. **Defend leading cities:** prioritize service quality and partner coverage in top markets while testing regional expansion.
4. **Develop partners and improve monitoring:** compare leading restaurant offers with mid-tier partners and track unmatched restaurant records and sustained KPI declines.

These are proposed actions, not measured outcomes. Controlled tests and additional data would be needed to estimate causal impact.

## Limitations and reproducibility

- 1,611 nonpositive sales rows were excluded from KPI calculations.
- 1,617 orders lack a matching restaurant; named restaurant rankings therefore do not represent all transactions.
- The 2017 and 2020 periods are partial years. Use complete periods (2018–2019) for full-year comparisons.
- Individual restaurant detail rows contain unusually large transaction values. Their validity and grain should be checked against the original data before operational use.
- The original datasets are available privately but are deliberately excluded from this repository (customer credentials and unverified sharing rights). The editable .pbix, exact DAX measures, Power Query steps and actual model diagram are not available. The independent validation below is reproducible with authorized originals; the exact Power BI model is not.

## Independent source-data validation

The five original CSVs contain approximately 1.95 million rows across orders, users, restaurants, food and menus. A newly added Python validation normalizes INR currency labels and excludes nonpositive sales and two USD rows; it independently reproduces the rounded dashboard headline KPIs: ₹986,564,268 revenue, 148,668 order rows, 2,431,444 units, 77,584 active customers and ₹6,636.02 AOV.

[Source validation findings](documentation/Source_Data_Validation.md) · [Data dictionary](documentation/Data_Dictionary.md) · [Validation script](analysis/validate.py) · [Monthly aggregate sales](data/aggregates/monthly_sales.csv)

The validation is supplementary work; it does not reproduce exact original DAX or Power Query logic. Raw CSVs are excluded because users.csv contains sensitive fields including emails and passwords, and redistribution permission has not been verified.

## Repository contents

| Location | Contents |
| --- | --- |
| [dashboard/](dashboard/) | Three-page dashboard export and Power BI link |
| [images/](images/) | Three dashboard previews and original screenshot |
| [reports/](reports/) | Six-page final report and eight-slide presentation |
| [documentation/](documentation/) | Metric definitions, conceptual model, methodology, limitations, publishing checklist |
| [data/](data/) | Dataset inventory, aggregate outputs and permission notes |
| [analysis/](analysis/) | Reproducible Python validation using authorized local data |

## Attribution

Completed as an academic capstone in the TripleTen Business Intelligence Analytics program. The project uses Zomato-related training data and is not presented as employment, consulting work, or an official analysis commissioned by Zomato. Third-party datasets and brands remain subject to their respective rights and permissions.
