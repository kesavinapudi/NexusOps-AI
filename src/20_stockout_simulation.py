import pandas as pd
import numpy as np
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

history = pd.read_csv(
    ROOT / "data" / "forecasting_data.csv"
).iloc[1:-1]

forecast = pd.read_csv(
    ROOT / "data" / "future_forecast.csv"
)

average_demand = forecast["predicted_units"].mean()
demand_std = history["units_sold"].std()

lead_time = 2
simulations = 10000

rng = np.random.default_rng(42)

demand = rng.normal(
    average_demand,
    demand_std,
    size=(simulations, lead_time)
)

demand = np.maximum(demand, 0)
total_demand = demand.sum(axis=1)

results = []

for stock in [600, 800, 1000, 1161, 1400]:

    risk = np.mean(total_demand > stock) * 100

    shortage = np.maximum(
        total_demand - stock, 0
    ).mean()

    results.append({
        "inventory": stock,
        "stockout_risk_pct": round(risk, 2),
        "expected_shortage": round(shortage, 2)
    })

results = pd.DataFrame(results)

results.to_csv(
    ROOT / "data" / "stockout_simulation.csv",
    index=False
)

print("NEXUSOPS AI - STOCKOUT SIMULATION")
print("Simulations:", simulations)
print(results.to_string(index=False))
print("\nStockout simulation completed!")