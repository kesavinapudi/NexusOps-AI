import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

data = pd.read_csv(
    ROOT / "data" / "forecasting_data.csv"
)

data = data.sort_values("wm_yr_wk")

# Exclude partial first and last weeks
data = data.iloc[1:-1].copy()

# Historical sales features
data["lag_1"] = data["units_sold"].shift(1)
data["lag_2"] = data["units_sold"].shift(2)
data["lag_4"] = data["units_sold"].shift(4)

# Rolling historical averages
data["rolling_mean_4"] = (
    data["units_sold"].shift(1).rolling(4).mean()
)

data["rolling_mean_12"] = (
    data["units_sold"].shift(1).rolling(12).mean()
)

data = data.dropna().reset_index(drop=True)

data.to_csv(
    ROOT / "data" / "forecasting_features.csv",
    index=False
)

print("NEXUSOPS AI - FEATURE ENGINEERING")
print("Total usable records:", len(data))
print("\nFirst 5 records:")
print(data.head())
print("\nFeature engineering completed!")