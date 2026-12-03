import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

sales = pd.read_csv(
    ROOT / "data" / "sales_train_evaluation.csv"
)
calendar = pd.read_csv(ROOT / "data" / "calendar.csv")

daily_sales = sales.filter(regex=r"^d_\d+$").sum()

daily = daily_sales.rename("units_sold").reset_index()
daily.columns = ["d", "units_sold"]

daily = daily.merge(calendar[["d", "date"]], on="d")
daily["date"] = pd.to_datetime(daily["date"])

monthly = daily.groupby(
    daily["date"].dt.to_period("M")
)["units_sold"].sum()

plt.figure(figsize=(14, 6))
monthly.plot(kind="line", color="navy", linewidth=2)

plt.title("NexusOps AI - Monthly Sales Trends")
plt.xlabel("Month")
plt.ylabel("Units Sold")
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig(ROOT / "dashboard" / "monthly_sales.png")
plt.show()