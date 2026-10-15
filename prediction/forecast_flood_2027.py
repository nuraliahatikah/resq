from pathlib import Path
import joblib
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "prediction" / "flood_in_malaysia_v2.csv"
MODEL_PATH = ROOT / "flood_random_forest.joblib"
OUTPUT_PATH = ROOT / "flood_district_predictions.csv"

PREDICTION_DATE = pd.Timestamp("2027-01-01")

# Approximate city/district-centre coordinates for map display.
KNOWN_COORDS = {
    "Johor Bahru": (1.4927, 103.7414),
    "Kota Bharu": (6.1254, 102.2381),
    "Kota Kinabalu": (5.9804, 116.0735),
    "Kuala Lumpur": (3.1390, 101.6869),
    "Kuantan": (3.8077, 103.3260),
    "Kuching": (1.5533, 110.3592),
    "Melaka": (2.1896, 102.2501),
    "Shah Alam": (3.0738, 101.5183),
}


def main():
    if not DATA_PATH.exists():
        raise FileNotFoundError(f"Dataset not found: {DATA_PATH}")

    if not MODEL_PATH.exists():
        raise FileNotFoundError(f"Model not found: {MODEL_PATH}")

    df = pd.read_csv(DATA_PATH, low_memory=False)
    df["DATE"] = pd.to_datetime(df["DATE"], errors="raise")

    artifact = joblib.load(MODEL_PATH)
    model = artifact["model"]
    feature_columns = artifact["feature_columns"]

    df["Month"] = df["DATE"].dt.month
    df["DayOfYear"] = df["DATE"].dt.dayofyear
    df["Year"] = df["DATE"].dt.year
    df["IsWeekend"] = (df["DATE"].dt.dayofweek >= 5).astype(int)

    # Build a historical January baseline for each district.
    january = df[df["DATE"].dt.month == 1].copy()

    if january.empty:
        raise ValueError("No historical January records found.")

    rows = []

    for district, group in january.groupby("District"):
        row = {"District": district}

        for column in feature_columns:
            if column == "District":
                row[column] = district
            elif column in {
                "Month", "DayOfYear", "Year", "IsWeekend"
            }:
                row[column] = {
                    "Month": 1,
                    "DayOfYear": PREDICTION_DATE.dayofyear,
                    "Year": PREDICTION_DATE.year,
                    "IsWeekend": int(
                        PREDICTION_DATE.dayofweek >= 5
                    ),
                }[column]
            elif column in group.columns:
                if pd.api.types.is_numeric_dtype(group[column]):
                    row[column] = group[column].median()
                else:
                    modes = group[column].mode()
                    row[column] = (
                        modes.iloc[0] if not modes.empty else None
                    )
            else:
                raise ValueError(
                    f"Cannot construct required feature: {column}"
                )

        rows.append(row)

    forecast = pd.DataFrame(rows)
    X = forecast[feature_columns]

    predicted = model.predict(X)
    probabilities = model.predict_proba(X)
    classes = list(model.named_steps["classifier"].classes_)

    # Coordinates from the latest historical record for each district.
    latest = (
        df.sort_values("DATE")
        .groupby("District")
        .tail(1)
        .set_index("District")
    )

    output = []

    for i, row in forecast.iterrows():
        district = row["District"]
        risk = str(predicted[i])
        probability_map = {
            str(cls): float(probabilities[i][j])
            for j, cls in enumerate(classes)
        }

        historical = latest.loc[district]
        latitude, longitude = KNOWN_COORDS.get(
            district, (np.nan, np.nan)
)

        output.append({
            "District": district,
            "Latitude": latitude,
            "Longitude": longitude,
            "Prediction_Date": PREDICTION_DATE.date().isoformat(),
            "Predicted_Risk": risk,
            "Risk_Probability": round(
                probability_map.get(risk, 0.0), 4
            ),
            "Probability_Low": round(
                probability_map.get("Low", 0.0), 4
            ),
            "Probability_Medium": round(
                probability_map.get("Medium", 0.0), 4
            ),
            "Probability_High": round(
                probability_map.get("High", 0.0), 4
            ),
            "Coordinates_Status": "historical coordinates",
            "Forecast_Type": "Historical January baseline scenario",
        })

    result = pd.DataFrame(output)
    result.to_csv(OUTPUT_PATH, index=False)

    print("\n=== RESQ 2027 BASELINE SCENARIO ===")
    print("Prediction date:", PREDICTION_DATE.date())
    print("Districts:", len(result))
    print(result[
        ["District", "Prediction_Date", "Predicted_Risk",
         "Risk_Probability"]
    ].to_string(index=False))
    print("\nSaved:", OUTPUT_PATH)
    print(
        "\nNOTE: Scenario-based model classifications, "
        "not validated real-world flood forecasts."
    )


if __name__ == "__main__":
    main()
