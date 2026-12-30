# Observed source schema

Column names below match the supplied CSV headers. No actual customer values or credentials are reproduced.

| Table | Column(s) | Observed meaning / type |
| --- | --- | --- |
| All five | Unnamed: 0 | Integer export index; not a business key. |
| orders | order_date | Date string; parsed successfully. |
| orders | sales_qty | Integer quantity. |
| orders | sales_amount | Integer transaction amount; currency-dependent. |
| orders | currency | Text currency code; includes INR, literal INR with backslash-r suffix, and USD. |
| orders | user_id | Integer customer reference. |
| orders | r_id | Restaurant reference; nullable, represented as float when read. |
| users | user_id | Unique integer customer key. |
| users | name, email, password | Sensitive text fields; excluded from analysis and public package. |
| users | Age, Family size | Integer attributes. |
| users | Gender, Marital Status, Occupation, Monthly Income, Educational Qualifications | Text customer attributes; only Age and Occupation needed for this validation. |
| restaurant | id | Unique integer restaurant key. |
| restaurant | name, city | Restaurant name and city/locality text. |
| restaurant | rating, rating_count, cost, cuisine | Text fields; parsing/normalization required before quantitative use. |
| restaurant | lic_no, link, address, menu | License and location/reference text; not used for validation. |
| food | f_id | Unique text food key. |
| food | item, veg_or_non_veg | Food description and dietary category. |
| menu | menu_id | Text menu identifier; not unique. |
| menu | r_id, f_id | Restaurant and food reference keys. |
| menu | cuisine, price | Text cuisine and price; cleaning needed before price analysis. |

The source verifies candidate join columns (orders.user_id → users.user_id; orders.r_id → restaurant.id; menu.r_id → restaurant.id; menu.f_id → food.f_id). The Power BI relationship direction, active status and precise query transformations are still not verified.
