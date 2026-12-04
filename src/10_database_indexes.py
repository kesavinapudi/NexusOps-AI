import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

with sqlite3.connect(ROOT / "data" / "nexusops.db") as conn:

    conn.execute("""
        CREATE INDEX IF NOT EXISTS idx_weekly_sales
        ON weekly_sales(store_id, item_id, wm_yr_wk)
    """)

    conn.execute("""
        CREATE INDEX IF NOT EXISTS idx_sell_prices
        ON sell_prices(store_id, item_id, wm_yr_wk)
    """)

    conn.commit()

print("NEXUSOPS AI - DATABASE OPTIMIZATION")
print("Weekly sales index created successfully!")
print("Pricing index created successfully!")