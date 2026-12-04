import pandas as pd
import numpy as np
from pathlib import Path
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error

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

X = data[features]
y = data["units_sold"]

# Chronological 80/20 split
split = int(len(data) * 0.8)

X_train = X.iloc[:split]
X_test = X.iloc[split:]

y_train = y.iloc[:split]
y_test = y.iloc[split:]

model = RandomForestRegressor(
    n_estimators=200,
    random_state=42,
    max_depth=5
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

baseline = X_test["lag_1"]

mae = mean_absolute_error(y_test, predictions)
rmse = np.sqrt(
    mean_squared_error(y_test, predictions)
)

baseline_mae = mean_absolute_error(
    y_test, baseline
)

print("NEXUSOPS AI - MODEL TRAINING")
print("Training records:", len(X_train))
print("Testing records:", len(X_test))
print("Random Forest MAE:", round(mae, 2))
print("Random Forest RMSE:", round(rmse, 2))
print("Baseline MAE:", round(baseline_mae, 2))

print("\nModel training completed!")
import joblib

(ROOT / "models").mkdir(exist_ok=True)

joblib.dump(
    model,
    ROOT / "models" / "demand_forecast.pkl"
)

results = pd.DataFrame({
    "wm_yr_wk": data.iloc[split:]["wm_yr_wk"].values,
    "actual_sales": y_test.values,
    "predicted_sales": predictions.round(2),
    "baseline_sales": baseline.values
})

results.to_csv(
    ROOT / "data" / "forecast_results.csv",
    index=False
)

print("\nModel saved successfully!")
print("Forecast results saved successfully!")
print(results.head(10))