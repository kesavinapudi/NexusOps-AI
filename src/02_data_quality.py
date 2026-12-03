import pandas as pd
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[1] / "data"

sales = pd.read_csv(DATA_DIR / "sales_train_evaluation.csv")
calendar = pd.read_csv(DATA_DIR / "calendar.csv")
prices = pd.read_csv(DATA_DIR / "sell_prices.csv")

print("NEXUSOPS AI - DATA QUALITY REPORT")
print("-" * 40)

for name, df in [
    ("Sales", sales),
    ("Calendar", calendar),
    ("Prices", prices)
]:
    print(f"\n{name} Dataset")
    print("Rows:", len(df))
    print("Missing values:", df.isna().sum().sum())
    print("Duplicate rows:", df.duplicated().sum())

day_columns = sales.filter(regex=r"^d_\d+$")

print("\nNegative sales values:",
      (day_columns < 0).sum().sum())

print("Invalid prices:",
      (prices["sell_price"] <= 0).sum())

print("\nData quality inspection completed!")