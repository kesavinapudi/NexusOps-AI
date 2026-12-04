import pandas as pd
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

with sqlite3.connect(ROOT / "data" / "nexusops.db") as conn:

    data = pd.read_sql_query("""
        SELECT
            wm_yr_wk,
            units_sold
        FROM weekly_sales
        WHERE item_id = 'FOODS_3_586'
        AND store_id = 'CA_3'
        ORDER BY wm_yr_wk
    """, conn)

print("NEXUSOPS AI - FORECASTING DATA")
print("Product: FOODS_3_586")
print("Store: CA_3")
print("Total weeks:", len(data))
print("Total units:", data["units_sold"].sum())
print("\nFirst 10 records:")
print(data.head(10))
print("\nStatistical Summary:")
print(data["units_sold"].describe())

data.to_csv(
    ROOT / "data" / "forecasting_data.csv",
    index=False
)

print("\nForecasting dataset prepared successfully!")