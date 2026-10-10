
"""RESQ flood-risk prediction service.

Loads Random Forest results exported to flood_district_predictions.csv.
This module consumes predictions; it does not train the model.
"""

import csv
import math
import re
from pathlib import Path

RISK_COLORS = {
    "High": "#EF4444",
    "Medium": "#F59E0B",
    "Low": "#16A34A",
    "Warning": "#EF4444",
}

PROJECT_ROOT = Path(__file__).resolve().parents[1]

CSV_CANDIDATES = [
    PROJECT_ROOT / "prediction" / "flood_district_predictions.csv",
    PROJECT_ROOT / "flood_district_predictions.csv",
]


def _slugify(value: str) -> str:
    value = value.strip().lower()
    return re.sub(r"[^a-z0-9]+", "-", value).strip("-")


def _number(value):
    try:
        if value is None or str(value).strip() == "":
            return None
        number = float(value)
        return number if math.isfinite(number) else None
    except (TypeError, ValueError):
        return None



from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent


def _find_csv():
    candidates = [
        BASE_DIR / "flood_prediction" / "flood_district_predictions.csv",
        BASE_DIR / "prediction" / "flood_district_predictions.csv",
        BASE_DIR / "flood_district_predictions.csv",
    ]

    for path in candidates:
        if path.is_file():
            print(f"Loading Random Forest predictions from: {path}")
            return path

    checked_paths = "\n".join(str(path) for path in candidates)
    raise FileNotFoundError(
        "Prediction CSV not found. Checked:\n" + checked_paths
    )


def get_predictions() -> list[dict]:
    csv_path = _find_csv()
    predictions = []

    with csv_path.open("r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        required = {
            "District", "Latitude", "Longitude",
            "Predicted_Risk", "Risk_Probability",
        }
        missing = required - set(reader.fieldnames or [])
        if missing:
            raise ValueError(
                f"Prediction CSV is missing columns: {', '.join(sorted(missing))}"
            )

        for row in reader:
            district = (row.get("District") or "").strip()
            risk = (row.get("Predicted_Risk") or "").strip().title()
            latitude = _number(row.get("Latitude"))
            longitude = _number(row.get("Longitude"))

            if not district or risk not in {"Low", "Medium", "High"}:
                continue
            if latitude is None or longitude is None:
                continue
            if not (-90 <= latitude <= 90 and -180 <= longitude <= 180):
                continue

            probability = _number(row.get("Risk_Probability"))
            probability_low = _number(row.get("Probability_Low"))
            probability_medium = _number(row.get("Probability_Medium"))
            probability_high = _number(row.get("Probability_High"))
            prediction_date = row.get("Prediction_Date", "")

            # Include common field names so the existing map UI can
            # consume the result without relying on the old mock dataset.
            predictions.append({
    # Basic fields used by the RESQ map
    "id": _slugify(district),
    "name": district,
    "district": district,
    "location": district,

    # Map coordinates
    "latitude": latitude,
    "longitude": longitude,

    # Risk classification
    "risk": risk,
    "risk_level": risk,
    "predicted_risk": risk,
    "color": RISK_COLORS[risk],

    # Random Forest probabilities
    "probability": probability,
    "risk_probability": probability,
    "probability_percent": (
        round(probability * 100, 2)
        if probability is not None else None
    ),
    "probability_low": probability_low,
    "probability_medium": probability_medium,
    "probability_high": probability_high,

    # Prediction date and source
    "prediction_date": prediction_date,
    "expected_date": prediction_date,
    "source": "Random Forest",

    # The CSV does not contain resource recommendations.
    # Resource recommendations based on predicted flood risk.
"recommended_resources": (
    {
        "boats": 3,
        "food_packs": 50,
        "volunteers": 15,
    }
    if risk == "High"
    else {
        "boats": 2,
        "food_packs": 30,
        "volunteers": 10,
    }
    if risk == "Medium"
    else {
        "boats": 0,
        "food_packs": 10,
        "volunteers": 4,
    }
),
})

    return sorted(predictions, key=lambda item: item["name"])


def get_prediction_by_id(prediction_id: str) -> dict | None:
    target = _slugify(prediction_id or "")
    for item in get_predictions():
        if item["id"] == target:
            return item
    return None


def get_nearest_prediction(
    latitude: float, longitude: float
) -> dict | None:
    predictions = get_predictions()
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


def risk_color(level: str) -> str:
    return RISK_COLORS.get(level, "#16A34A")


def _haversine(lat1, lon1, lat2, lon2) -> float:
    to_rad = math.radians
    d_lat = to_rad(lat2 - lat1)
    d_lon = to_rad(lon2 - lon1)

    a = (
        math.sin(d_lat / 2) ** 2
        + math.cos(to_rad(lat1))
        * math.cos(to_rad(lat2))
        * math.sin(d_lon / 2) ** 2
    )
    return 2 * 6371 * math.asin(math.sqrt(min(1.0, a)))
