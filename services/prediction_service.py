"""RESQ date-specific flood-risk prediction service."""

import csv
import math
import re
from pathlib import Path
from datetime import date

PROJECT_ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = PROJECT_ROOT / "flood_district_predictions.csv"

RISK_COLORS = {
    "High": "#EF4444",
    "Medium": "#F59E0B",
    "Low": "#16A34A",
}

START_DATE = date(2027, 1, 1)
END_DATE = date(2027, 12, 31)


def _slugify(value):
    return re.sub(
        r"[^a-z0-9]+", "-", value.strip().lower()
    ).strip("-")


def _number(value):
    try:
        number = float(value)
        return number if math.isfinite(number) else None
    except (TypeError, ValueError):
        return None


def get_predictions(prediction_date=None):
    if not CSV_PATH.is_file():
        raise FileNotFoundError(
            f"Prediction CSV not found: {CSV_PATH}"
        )

    if prediction_date is None:
        prediction_date = START_DATE

    if isinstance(prediction_date, str):
        try:
            prediction_date = date.fromisoformat(prediction_date)
        except ValueError:
            raise ValueError("Invalid prediction date.")

    if not START_DATE <= prediction_date <= END_DATE:
        raise ValueError(
            "Prediction date must be between 2027-01-01 and 2027-12-31."
        )

    selected_date = prediction_date.isoformat()
    predictions = []

    with CSV_PATH.open(
        "r", encoding="utf-8-sig", newline=""
    ) as file:
        reader = csv.DictReader(file)

        required = {
            "District",
            "Latitude",
            "Longitude",
            "Prediction_Date",
            "Predicted_Risk",
            "Risk_Probability",
        }

        missing = required - set(reader.fieldnames or [])

        if missing:
            raise ValueError(
                "Missing CSV columns: "
                + ", ".join(sorted(missing))
            )

        for row in reader:
            if (row.get("Prediction_Date") or "").strip() != selected_date:
                continue

            district = (row.get("District") or "").strip()
            risk = (row.get("Predicted_Risk") or "").strip().title()

            latitude = _number(row.get("Latitude"))
            longitude = _number(row.get("Longitude"))
            probability = _number(row.get("Risk_Probability"))

            if not district or risk not in RISK_COLORS:
                continue

            if latitude is None or longitude is None:
                continue

            if not (-90 <= latitude <= 90):
                continue

            if not (-180 <= longitude <= 180):
                continue

            predictions.append({
                "id": _slugify(district),
                "name": district,
                "district": district,
                "location": district,
                "latitude": latitude,
                "longitude": longitude,
                "risk": risk,
                "risk_level": risk,
                "predicted_risk": risk,
                "color": RISK_COLORS[risk],
                "probability": probability,
                "risk_probability": probability,
                "probability_percent": (
                    round(probability * 100, 2)
                    if probability is not None else None
                ),
                "probability_low": _number(row.get("Probability_Low")),
                "probability_medium": _number(row.get("Probability_Medium")),
                "probability_high": _number(row.get("Probability_High")),
                "prediction_date": selected_date,
                "expected_date": selected_date,
                "forecast_type": row.get("Forecast_Type", ""),
                "recommended_resources": {
                    "boats": 5 if risk == "High" else 2 if risk == "Medium" else 0,
                    "food_packs": 500 if risk == "High" else 200 if risk == "Medium" else 0,
                    "volunteers": 50 if risk == "High" else 20 if risk == "Medium" else 5,
                },
                "source": "Random Forest",
            })

    return sorted(predictions, key=lambda item: item["name"])


def get_prediction_by_id(prediction_id, prediction_date=None):
    target = _slugify(prediction_id or "")

    for item in get_predictions(prediction_date):
        if item["id"] == target:
            return item

    return None


def get_nearest_prediction(latitude, longitude, prediction_date=None):
    predictions = get_predictions(prediction_date)

    if not predictions:
        return None

    return min(
        predictions,
        key=lambda item: _haversine(
            latitude,
            longitude,
            item["latitude"],
            item["longitude"],
        ),
    )


def risk_color(level):
    return RISK_COLORS.get(level, "#16A34A")


def _haversine(lat1, lon1, lat2, lon2):
    to_rad = math.radians
    d_lat = to_rad(lat2 - lat1)
    d_lon = to_rad(lon2 - lon1)

    a = (
        math.sin(d_lat / 2) ** 2
        + math.cos(to_rad(lat1))
        * math.cos(to_rad(lat2))
        * math.sin(d_lon / 2) ** 2
    )

    return 2 * 6371 * math.asin(
        math.sqrt(min(1.0, a))
    )
