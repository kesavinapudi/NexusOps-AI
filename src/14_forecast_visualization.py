import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

results = pd.read_csv(
    ROOT / "data" / "forecast_results.csv"
)

plt.figure(figsize=(14, 6))

plt.plot(
    results.index,
    results["actual_sales"],
    label="Actual Sales",
    color="blue"
)

plt.plot(
    results.index,
    results["predicted_sales"],
    label="Random Forest Prediction",
    color="green",
    linestyle="--"
)

plt.plot(
    results.index,
    results["baseline_sales"],
    label="Baseline Prediction",
    color="gray",
    alpha=0.6
)

plt.title("NexusOps AI - Demand Forecast Evaluation")
plt.xlabel("Test Week")
plt.ylabel("Units Sold")
plt.legend()
plt.grid(alpha=0.2)
plt.tight_layout()

plt.savefig(
    ROOT / "dashboard" / "forecast_evaluation.png",
    dpi=150
)

plt.show()