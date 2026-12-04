import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

DB_PATH = ROOT / "data" / "nexusops.db"

with sqlite3.connect(DB_PATH) as conn:
    print("NEXUSOPS AI - DATABASE SETUP")
    print("-" * 40)
    print("Database created successfully!")
    print("Database location:", DB_PATH)