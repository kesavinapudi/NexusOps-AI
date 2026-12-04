import pandas as pd
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

history = pd.read_csv(
    ROOT / "data" / "forecasting_data.csv"
).iloc[1:-1]

forecast = pd.read_csv(
    ROOT / "data" / "future_forecast.csv"
)

# Simulated inventory assumptions
current_stock = 600
lead_time = 2
service_factor = 1.645

average_demand = forecast["predicted_units"].mean()
demand_std = history["units_sold"].std()

safety_stock = math.ceil(
    service_factor * demand_std * math.sqrt(lead_time)
)

reorder_point = math.ceil(
    average_demand * lead_time + safety_stock
)

print("NEXUSOPS AI - INVENTORY PLANNING")
print("Product: FOODS_3_586")
print("Store: CA_3")
print("Simulated current stock:", current_stock)
print("Lead time:", lead_time, "weeks")
print("Average weekly demand:", round(average_demand, 2))
print("Safety stock:", safety_stock)
print("Reorder point:", reorder_point)

if current_stock <= reorder_point:
    print("Recommendation: REORDER NOW")
else:
    print("Recommendation: MONITOR INVENTORY")

print("\nInventory simulation completed!")