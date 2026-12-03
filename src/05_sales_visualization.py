import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

sales = pd.read_csv(
    ROOT / "data" / "sales_train_evaluation.csv"
)

day_columns = sales.filter(regex=r"^d_\d+$").columns
sales["total_units"] = sales[day_columns].sum(axis=1)

category_sales = sales.groupby("cat_id")["total_units"].sum()

plt.figure(figsize=(10, 6))
category_sales.sort_values(ascending=False).plot(
    kind="bar", color=["green", "blue", "orange"]
)

plt.title("NexusOps AI - Sales by Category")
plt.xlabel("Product Category")
plt.ylabel("Total Units Sold")
plt.xticks(rotation=0)
plt.ticklabel_format(style="plain", axis="y")
plt.tight_layout()

plt.savefig(ROOT / "dashboard" / "category_sales.png")
plt.show()