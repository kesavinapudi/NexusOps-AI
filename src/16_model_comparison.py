import pandas as pd
import numpy as np
from pathlib import Path
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error

ROOT = Path(__file__).resolve().parents[1]

data = pd.read_csv(
    ROOT / "data" / "forecasting_features.csv"
)

features = [
    "lag_1",
    "lag_2",
    "lag_4",
    "rolling_mean_4",
    "rolling_mean_12"
]

split = int(len(data) * 0.8)

X_train = data[features].iloc[:split]
X_test = data[features].iloc[split:]

y_train = data["units_sold"].iloc[:split]
y_test = data["units_sold"].iloc[split:]

models = {
    "Linear Regression": LinearRegression(),
    "Random Forest": RandomForestRegressor(
        n_estimators=200,
        max_depth=5,
        random_state=42
    )
}

results = []

def evaluate(name, predictions):
    results.append({
        "model": name,
        "MAE": round(
            mean_absolute_error(y_test, predictions), 2
        ),
        "RMSE": round(
            np.sqrt(mean_squared_error(y_test, predictions)), 2
        )
    })

evaluate("Previous Week", X_test["lag_1"])
evaluate("Moving Average", X_test["rolling_mean_4"])

for name, model in models.items():
    model.fit(X_train, y_train)
    evaluate(name, model.predict(X_test))

comparison = pd.DataFrame(results)
comparison = comparison.sort_values("MAE")

comparison.to_csv(
    ROOT / "data" / "model_comparison.csv",
    index=False
)

print("NEXUSOPS AI - MODEL COMPARISON")
print(comparison.to_string(index=False))
print("\nModel comparison completed!")