import pandas as pd
import numpy as np
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

forecast = pd.read_csv(
    ROOT / "data" / "future_forecast.csv"
)

annual_demand = forecast["predicted_units"].mean() * 52

ordering_cost = 50
holding_cost = 2

quantities = np.arange(200, 3001, 10)

results = pd.DataFrame({
    "order_quantity": quantities
})

results["ordering_cost"] = (
    annual_demand / quantities * ordering_cost
)

results["holding_cost"] = (
    quantities / 2 * holding_cost
)

results["total_cost"] = (
    results["ordering_cost"]
    + results["holding_cost"]
)

best = results.loc[results["total_cost"].idxmin()]

results.to_csv(
    ROOT / "data" / "inventory_cost_simulation.csv",
    index=False
)

print("NEXUSOPS AI - INVENTORY COST SIMULATION")
print("Scenarios evaluated:", len(results))
print("Best order quantity:", int(best["order_quantity"]))
print("Minimum annual cost:", round(best["total_cost"], 2))
print("\nCost simulation completed!")