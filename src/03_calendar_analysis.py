import pandas as pd
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[1] / "data"

calendar = pd.read_csv(DATA_DIR / "calendar.csv")

print("NEXUSOPS AI - CALENDAR ANALYSIS")
print("-" * 40)

print("\nMissing values by column:")
print(calendar.isna().sum())

print("\nAvailable columns:")
print(calendar.columns.tolist())

print("\nDate range:")
print("Start:", calendar["date"].min())
print("End:", calendar["date"].max())

print("\nCalendar analysis completed!")