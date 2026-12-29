"""Validate the capstone from authorized local CSVs; output aggregate data only.

Usage: python analysis/validate.py --data-dir /path/to/private/csvs
Requires pandas. Customer names, emails and passwords are never read.
"""
import argparse
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--data-dir", type=Path, required=True)
args = parser.parse_args()
out = ROOT / "data" / "aggregates"
out.mkdir(parents=True, exist_ok=True)

orders = pd.read_csv(args.data_dir / "orders.csv", usecols=[
    "order_date", "sales_qty", "sales_amount", "currency", "user_id", "r_id"])
users = pd.read_csv(args.data_dir / "users.csv", usecols=["user_id", "Age", "Occupation"])
restaurants = pd.read_csv(args.data_dir / "restaurant.csv", usecols=["id", "name"])
food = pd.read_csv(args.data_dir / "food.csv", usecols=["f_id"])
menu = pd.read_csv(args.data_dir / "menu.csv", usecols=["menu_id", "r_id", "f_id"])
# Strip literal backslash-r sequences and whitespace, not just whitespace.
orders["currency_clean"] = orders["currency"].str.replace(r"\r", "", regex=False).str.strip().str.upper()
orders["date"] = pd.to_datetime(orders["order_date"], errors="raise")
valid = orders.loc[(orders.sales_amount > 0) & orders.currency_clean.eq("INR")].copy()
assert users.user_id.is_unique and restaurants.id.is_unique and food.f_id.is_unique
assert valid.user_id.isin(users.user_id).all()
customers = valid.merge(users, on="user_id", validate="many_to_one")
counts = valid.user_id.value_counts()
repeat_ids = counts[counts > 1].index
monthly = valid.groupby(valid.date.dt.to_period("M").astype(str)).agg(
    revenue_inr=("sales_amount", "sum"), order_rows=("sales_amount", "size"),
    quantity=("sales_qty", "sum")).reset_index(names="month")
monthly["average_order_value_inr"] = (monthly.revenue_inr / monthly.order_rows).round(2)
monthly.to_csv(out / "monthly_sales.csv", index=False)
metrics = {
    "source_order_rows": len(orders),
    "nonpositive_sales_rows": int(orders.sales_amount.le(0).sum()),
    "usd_order_rows": int(orders.currency_clean.eq("USD").sum()),
    "valid_positive_inr_order_rows": len(valid),
    "valid_positive_inr_revenue": int(valid.sales_amount.sum()),
    "valid_positive_inr_quantity": int(valid.sales_qty.sum()),
    "active_customers": int(valid.user_id.nunique()),
    "average_order_value_inr": round(valid.sales_amount.mean(), 2),
    "all_unmatched_restaurant_rows": int((~orders.r_id.isin(restaurants.id)).sum()),
    "valid_unmatched_restaurant_rows": int((~valid.r_id.isin(restaurants.id)).sum()),
    "valid_sales_rows_at_least_1m_inr": int(valid.sales_amount.ge(1_000_000).sum()),
    "repeat_customer_revenue_inr": int(valid.loc[valid.user_id.isin(repeat_ids), "sales_amount"].sum()),
    "one_time_customer_revenue_inr": int(valid.loc[~valid.user_id.isin(repeat_ids), "sales_amount"].sum()),
    "under_25_revenue_inr": int(customers.loc[customers.Age.lt(25), "sales_amount"].sum()),
    "student_revenue_inr": int(customers.loc[customers.Occupation.str.strip().str.lower().eq("student"), "sales_amount"].sum()),
    "source_users_rows": len(users),
    "source_restaurant_rows": len(restaurants),
    "source_food_rows": len(food),
    "source_menu_rows": len(menu),
    "menu_distinct_ids": int(menu.menu_id.nunique()),
    "menu_rows_with_repeated_id_beyond_first": int(menu.menu_id.duplicated().sum()),
    "menu_unmatched_food_rows": int((~menu.f_id.isin(food.f_id)).sum()),
    "menu_unmatched_restaurant_rows": int((~menu.r_id.isin(restaurants.id)).sum()),
}
pd.DataFrame(metrics.items(), columns=["metric","value"]).to_csv(out / "validation_summary.csv", index=False)
# No individual customer or restaurant-level source records are written.
print(pd.Series(metrics).to_string())
