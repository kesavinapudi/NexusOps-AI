import sqlite3
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"

print("NEXUSOPS AI - DATABASE IMPORT")
print("-" * 40)

with sqlite3.connect(DATA_DIR / "nexusops.db") as conn:

    sales = pd.read_csv(
        DATA_DIR / "sales_train_evaluation.csv"
    )

    day_columns = sales.filter(regex=r"^d_\d+$").columns

    sales["total_units"] = sales[day_columns].sum(axis=1)

    sales_summary = sales[
        ["id", "item_id", "dept_id", "cat_id",
         "store_id", "state_id", "total_units"]
    ]

    sales_summary.to_sql(
        "sales_summary", conn,
        if_exists="replace", index=False
    )

    print("Sales summary imported:", len(sales_summary))

    calendar = pd.read_csv(DATA_DIR / "calendar.csv")

    calendar.to_sql(
        "calendar", conn,
        if_exists="replace", index=False
    )

    print("Calendar imported:", len(calendar))

    for i, chunk in enumerate(pd.read_csv(
        DATA_DIR / "sell_prices.csv",
        chunksize=100000
    )):
        chunk.to_sql(
            "sell_prices", conn,
            if_exists="replace" if i == 0 else "append",
            index=False
        )

    count = conn.execute(
        "SELECT COUNT(*) FROM sell_prices"
    ).fetchone()[0]

    print("Pricing records imported:", count)

print("Database import completed successfully!")