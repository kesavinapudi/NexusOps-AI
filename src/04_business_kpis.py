import pandas as pd
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[1] / "data"

sales = pd.read_csv(DATA_DIR / "sales_train_evaluation.csv")

day_columns = sales.filter(regex=r"^d_\d+$").columns

sales["total_units"] = sales[day_columns].sum(axis=1)

print("NEXUSOPS AI - BUSINESS KPI REPORT")
print("-" * 40)

print("Total products:", sales["item_id"].nunique())
print("Total stores:", sales["store_id"].nunique())
print("Total states:", sales["state_id"].nunique())
print("Total categories:", sales["cat_id"].nunique())
print("Total units sold:", sales["total_units"].sum())

print("\nSales by category:")
print(sales.groupby("cat_id")["total_units"].sum()
      .sort_values(ascending=False))

print("\nSales by state:")
print(sales.groupby("state_id")["total_units"].sum()
      .sort_values(ascending=False))

print("\nTop 5 stores:")
print(sales.groupby("store_id")["total_units"].sum()
      .sort_values(ascending=False).head(5))

print("\nBusiness KPI analysis completed!")