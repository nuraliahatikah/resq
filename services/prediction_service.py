"""Mock flood-risk prediction service.

The production Random Forest model will classify flood risk using
meteorological, hydrological, temporal and geographical features.
This frontend service only consumes prediction results. It does not train a model.
"""

from __future__ import annotations

import math
from copy import deepcopy

from data.mock_data import PREDICTIONS

RISK_COLORS = {
    "High": "#EF4444",
    "Warning": "#EF4444",
    "Medium": "#F59E0B",
    "Low": "#16A34A",
}


def get_predictions() -> list[dict]:
    return deepcopy(PREDICTIONS)


def get_prediction_by_id(prediction_id: str) -> dict | None:
    for item in PREDICTIONS:
        if item["id"] == prediction_id:
            return deepcopy(item)
    return None


def get_nearest_prediction(latitude: float, longitude: float) -> dict | None:
    if not PREDICTIONS:
        return None
    nearest = min(
        PREDICTIONS,
        key=lambda item: _haversine(latitude, longitude, item["latitude"], item["longitude"]),
    )
    return deepcopy(nearest)


def risk_color(level: str) -> str:
    return RISK_COLORS.get(level, "#16A34A")


def _haversine(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    to_rad = math.radians
    d_lat = to_rad(lat2 - lat1)
    d_lon = to_rad(lon2 - lon1)
    a = math.sin(d_lat / 2) ** 2 + math.cos(to_rad(lat1)) * math.cos(to_rad(lat2)) * math.sin(d_lon / 2) ** 2
    return 2 * 6371 * math.asin(math.sqrt(a))
