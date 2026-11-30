from pathlib import Path
import joblib
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "prediction" / "flood_in_malaysia_v2.csv"
MODEL_PATH = ROOT / "flood_random_forest.joblib"
OUTPUT_PATH = ROOT / "flood_district_predictions.csv"

START_DATE = pd.Timestamp("2027-01-01")
END_DATE = pd.Timestamp("2027-12-31")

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

    # Historical monthly baseline for each district.
    monthly_baselines = {}

    for (district, month), group in df.groupby(
        ["District", "Month"]
    ):
        monthly_baselines[(district, int(month))] = group

    districts = sorted(df["District"].dropna().unique())
    dates = pd.date_range(START_DATE, END_DATE, freq="D")

    forecast_rows = []
    output_details = []

    for prediction_date in dates:
        for district in districts:
            group = monthly_baselines.get(
                (district, prediction_date.month)
            )

            if group is None or group.empty:
                raise ValueError(
                    f"No historical baseline for {district}, "
                    f"month {prediction_date.month}"
                )

            row = {}

            for column in feature_columns:
                if column == "District":
                    row[column] = district

                elif column == "Month":
                    row[column] = prediction_date.month

                elif column == "DayOfYear":
                    row[column] = prediction_date.dayofyear

                elif column == "Year":
                    row[column] = prediction_date.year

                elif column == "IsWeekend":
                    row[column] = int(
                        prediction_date.dayofweek >= 5
                    )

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

            forecast_rows.append(row)
            output_details.append({
                "District": district,
                "Prediction_Date": prediction_date.date().isoformat(),
            })

    forecast = pd.DataFrame(forecast_rows)
    X = forecast[feature_columns]

    predicted = model.predict(X)
    probabilities = model.predict_proba(X)
    classes = list(model.named_steps["classifier"].classes_)

    output = []

    for i, details in enumerate(output_details):
        district = details["District"]
        risk = str(predicted[i])

        probability_map = {
            str(cls): float(probabilities[i][j])
            for j, cls in enumerate(classes)
        }

        latitude, longitude = KNOWN_COORDS.get(
            district, (np.nan, np.nan)
        )

        output.append({
            "District": district,
            "Latitude": latitude,
            "Longitude": longitude,
            "Prediction_Date": details["Prediction_Date"],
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
            "Forecast_Type": (
                "Historical monthly baseline scenario (2020-2025)"
            ),
        })

    result = pd.DataFrame(output)
    result.to_csv(OUTPUT_PATH, index=False)

    print("\n=== RESQ 2027 DAILY SCENARIO PREDICTIONS ===")
    print("Start date:", START_DATE.date())
    print("End date:", END_DATE.date())
    print("Total dates:", len(dates))
    print("Total districts:", len(districts))
    print("Total prediction records:", len(result))

    print("\n=== FIRST DATE ===")
    print(
        result[result["Prediction_Date"] == "2027-01-01"][
            ["District", "Predicted_Risk", "Risk_Probability"]
        ].to_string(index=False)
    )

    print("\n=== LAST DATE ===")
    print(
        result[result["Prediction_Date"] == "2027-12-31"][
            ["District", "Predicted_Risk", "Risk_Probability"]
        ].to_string(index=False)
    )

    print("\nSaved:", OUTPUT_PATH)
    print(
        "\nNOTE: These are historical monthly baseline scenario "
        "classifications, not validated real-world daily flood forecasts."
    )


if __name__ == "__main__":
    main()
