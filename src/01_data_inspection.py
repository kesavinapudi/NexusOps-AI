import pandas as pd
from pathlib import Path

# Locate the dataset folder
DATA_DIR = Path(__file__).resolve().parents[1] / "data"

# Load datasets
sales = pd.read_csv(DATA_DIR / "sales_train_evaluation.csv")
calendar = pd.read_csv(DATA_DIR / "calendar.csv")
prices = pd.read_csv(DATA_DIR / "sell_prices.csv")

# Display dataset dimensions
print("NEXUSOPS AI - DATA INSPECTION")
print("-" * 40)

print("Sales dataset:", sales.shape)
print("Calendar dataset:", calendar.shape)
print("Prices dataset:", prices.shape)

# Preview sales data
print("\nSales data preview:")
print(sales.iloc[:5, :10])

print("\nData loaded successfully!")