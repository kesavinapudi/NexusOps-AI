import pandas as pd
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

forecast = pd.read_csv(
    ROOT / "data" / "future_forecast.csv"
)

weekly_demand = forecast["predicted_units"].mean()
annual_demand = weekly_demand * 52

# Simulated cost assumptions
ordering_cost = 50
holding_cost = 2
unit_cost = 1.20

eoq = math.ceil(
    math.sqrt(
        (2 * annual_demand * ordering_cost)
        / holding_cost
    )
)

orders_per_year = annual_demand / eoq

annual_ordering_cost = (
    orders_per_year * ordering_cost
)

annual_holding_cost = (
    eoq / 2 * holding_cost
)

total_cost = (
    annual_ordering_cost + annual_holding_cost
)

print("NEXUSOPS AI - ORDER OPTIMIZATION")
print("Estimated annual demand:", round(annual_demand))
print("Economic order quantity:", eoq)
print("Orders per year:", round(orders_per_year, 2))
print("Annual ordering cost:", round(annual_ordering_cost, 2))
print("Annual holding cost:", round(annual_holding_cost, 2))
print("Total relevant annual cost:", round(total_cost, 2))
print("Estimated purchase cost per order:", round(eoq * unit_cost, 2))

print("\nOrder optimization completed!")