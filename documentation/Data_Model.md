# Conceptual data model

The original presentation describes orders, customers/users, restaurants and a date table. The diagram below expresses their **conceptual analytical roles**. It is not an export of the actual Power BI model, and does not assert key names, cardinality, or relationship direction.

```mermaid
flowchart LR
    D["Date<br/>Year, month"] --> O["Orders<br/>Sales, quantity"]
    C["Customers<br/>Age, gender, occupation"] --> O
    R["Restaurants<br/>Name, clean city"] --> O
```

| Data subject | Fields or concepts evidenced in the dashboard |
| --- | --- |
| Orders | Sales amount (INR), quantity, order activity |
| Customers | Age group, gender, occupation, repeat status |
| Restaurants | Restaurant name, cleaned city |
| Calendar | Year, year-month |

The presentation states that each order row is treated as one order because the source lacked an explicit order identifier.

## To verify with original file

- Exact tables/column names and types.
- Primary and foreign keys and model relationships.
- Actual source files and relationship cardinality.
- Date table construction, marked date table status and filter direction.
- Duplicate/grain checks, unmatched restaurant handling, and repeat buyer classification.

Source: [presentation](../reports/Zomato_Sales_Analysis_Final_Presentation.pptx), slides 2–3; [dashboard export](../dashboard/Dashboard_Export.pdf).
