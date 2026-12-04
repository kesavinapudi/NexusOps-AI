import pandas as pd
from pathlib import Path
from sklearn.ensemble import RandomForestRegressor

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

# Retrain using all available complete weeks
model = RandomForestRegressor(
    n_estimators=200,
    random_state=42,
    max_depth=5
)

model.fit(data[features], data["units_sold"])

history = data["units_sold"].tolist()
forecasts = []

for week in range(1, 5):

    inputs = pd.DataFrame([{
        "lag_1": history[-1],
        "lag_2": history[-2],
        "lag_4": history[-4],
        "rolling_mean_4": sum(history[-4:]) / 4,
        "rolling_mean_12": sum(history[-12:]) / 12
    }])

    prediction = max(0, model.predict(inputs)[0])

    forecasts.append({
        "forecast_week": week,
        "predicted_units": round(prediction)
    })

    history.append(prediction)

results = pd.DataFrame(forecasts)

results.to_csv(
    ROOT / "data" / "future_forecast.csv",
    index=False
)

print("NEXUSOPS AI - DEMAND FORECAST")
print(results.to_string(index=False))
print("\nTotal predicted demand:",
      results["predicted_units"].sum())
print("Forecast completed successfully!")