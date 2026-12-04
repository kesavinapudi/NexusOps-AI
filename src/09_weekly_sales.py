import pandas as pd
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"

sales = pd.read_csv(DATA / "sales_train_evaluation.csv")
calendar = pd.read_csv(DATA / "calendar.csv")

weekly = pd.DataFrame({
    "item_id": sales["item_id"],
    "store_id": sales["store_id"]
})

for week, group in calendar.groupby("wm_yr_wk"):
    days = [d for d in group["d"] if d in sales.columns]

    if days:
        weekly[str(week)] = sales[days].sum(axis=1)

weekly = weekly.melt(
    id_vars=["item_id", "store_id"],
    var_name="wm_yr_wk",
    value_name="units_sold"
)

weekly["wm_yr_wk"] = weekly["wm_yr_wk"].astype(int)

assert weekly["units_sold"].sum() == 66927173

with sqlite3.connect(DATA / "nexusops.db") as conn:
    weekly.to_sql(
        "weekly_sales",
        conn,
        if_exists="replace",
        index=False
    )

print("NEXUSOPS AI - WEEKLY SALES PIPELINE")
print("Weekly records:", len(weekly))
print("Total units:", weekly["units_sold"].sum())
print("Pipeline completed successfully!")