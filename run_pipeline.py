import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

scripts = [
    "01_data_inspection.py",
    "02_data_quality.py",
    "03_calendar_analysis.py",
    "04_business_kpis.py",
    "07_create_database.py",
    "08_import_database.py",
    "09_weekly_sales.py",
    "10_database_indexes.py",
    "11_forecasting_data.py",
    "12_forecasting_features.py",
    "13_train_forecasting_model.py",
    "15_future_forecast.py",
    "16_model_comparison.py",
    "17_inventory_planning.py",
    "18_order_optimization.py",
    "19_inventory_cost_simulation.py",
    "20_stockout_simulation.py"
]

print("NEXUSOPS AI - AUTOMATED PIPELINE")

for script in scripts:
    print(f"\nRunning: {script}", flush=True)

    subprocess.run(
        [sys.executable, str(ROOT / "src" / script)],
        cwd=ROOT,
        check=True
    )

print("\nRunning automated tests...")

subprocess.run(
    [sys.executable, "-m", "unittest",
     "discover", "-s", "tests", "-v"],
    cwd=ROOT,
    check=True
)

print("\nPIPELINE COMPLETED SUCCESSFULLY")