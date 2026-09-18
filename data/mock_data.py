DEFAULT_PROFILE = {
    "full_name": "Ahmad Rizal",
    "email": "ahmad.rizal@ngo.org.my",
    "organization": "NGO Malaysia",
    "phone": "+60 12-345 6789",
    "role_label": "NGO Coordinator",
    "role": "ngo",
}

PREDICTIONS = [
    {
        "id": "kuala-krai",
        "location": "Kuala Krai, Kelantan",
        "latitude": 5.531,
        "longitude": 102.201,
        "risk_level": "High",
        "probability": 0.92,
        "expected_date": "22 July 2026",
        "recommended_resources": {"boats": 3, "food_packs": 50, "volunteers": 15},
    },
    {
        "id": "kota-bharu",
        "location": "Kota Bharu, Kelantan",
        "latitude": 6.1254,
        "longitude": 102.2381,
        "risk_level": "High",
        "probability": 0.88,
        "expected_date": "22 July 2026",
        "recommended_resources": {"boats": 4, "food_packs": 70, "volunteers": 20},
    },
    {
        "id": "kuantan",
        "location": "Kuantan, Pahang",
        "latitude": 3.8077,
        "longitude": 103.326,
        "risk_level": "Medium",
        "probability": 0.64,
        "expected_date": "22 July 2026",
        "recommended_resources": {"boats": 2, "food_packs": 30, "volunteers": 10},
    },
    {
        "id": "kuala-lumpur",
        "location": "Kuala Lumpur",
        "latitude": 3.139,
        "longitude": 101.6869,
        "risk_level": "High",
        "probability": 0.81,
        "expected_date": "22 July 2026",
        "recommended_resources": {"boats": 2, "food_packs": 40, "volunteers": 18},
    },
    {
        "id": "johor-bahru",
        "location": "Johor Bahru, Johor",
        "latitude": 1.4927,
        "longitude": 103.7414,
        "risk_level": "Medium",
        "probability": 0.58,
        "expected_date": "22 July 2026",
        "recommended_resources": {"boats": 1, "food_packs": 25, "volunteers": 8},
    },
    {
        "id": "shah-alam",
        "location": "Shah Alam, Selangor",
        "latitude": 3.0733,
        "longitude": 101.5185,
        "risk_level": "Medium",
        "probability": 0.55,
        "expected_date": "22 July 2026",
        "recommended_resources": {"boats": 1, "food_packs": 20, "volunteers": 8},
    },
    {
        "id": "ipoh",
        "location": "Ipoh, Perak",
        "latitude": 4.5975,
        "longitude": 101.0901,
        "risk_level": "Low",
        "probability": 0.22,
        "expected_date": "23 July 2026",
        "recommended_resources": {"boats": 0, "food_packs": 10, "volunteers": 4},
    },
    {
        "id": "alor-setar",
        "location": "Alor Setar, Kedah",
        "latitude": 6.1248,
        "longitude": 100.3678,
        "risk_level": "Low",
        "probability": 0.28,
        "expected_date": "23 July 2026",
        "recommended_resources": {"boats": 1, "food_packs": 12, "volunteers": 5},
    },
    {
        "id": "kuala-terengganu",
        "location": "Kuala Terengganu, Terengganu",
        "latitude": 5.3298,
        "longitude": 103.137,
        "risk_level": "Medium",
        "probability": 0.61,
        "expected_date": "22 July 2026",
        "recommended_resources": {"boats": 2, "food_packs": 28, "volunteers": 9},
    },
    {
        "id": "kota-kinabalu",
        "location": "Kota Kinabalu, Sabah",
        "latitude": 5.9804,
        "longitude": 116.0735,
        "risk_level": "Low",
        "probability": 0.18,
        "expected_date": "24 July 2026",
        "recommended_resources": {"boats": 0, "food_packs": 8, "volunteers": 3},
    },
    {
        "id": "kuching",
        "location": "Kuching, Sarawak",
        "latitude": 1.5533,
        "longitude": 110.3592,
        "risk_level": "Low",
        "probability": 0.2,
        "expected_date": "24 July 2026",
        "recommended_resources": {"boats": 0, "food_packs": 10, "volunteers": 4},
    },
]

LATEST_ALERTS = [
    {
        "id": "a1",
        "title": "High Flood Risk",
        "location": "Kuala Krai, Kelantan",
        "datetime": "22 July 2026, 10:30 AM",
        "risk_level": "High",
    },
    {
        "id": "a2",
        "title": "Moderate Flood Risk",
        "location": "Kuantan, Pahang",
        "datetime": "22 July 2026, 06:15 AM",
        "risk_level": "Medium",
    },
    {
        "id": "a3",
        "title": "Flood Warning",
        "location": "Johor Bahru, Johor",
        "datetime": "22 July 2026, 08:45 AM",
        "risk_level": "Warning",
    },
]

PLACES = [
    {"id": "ngo-kl", "name": "NGO Malaysia HQ", "type": "ngo", "latitude": 3.1569, "longitude": 101.7123, "state": "Kuala Lumpur"},
    {"id": "ngo-kb", "name": "Mercy Kelantan", "type": "ngo", "latitude": 6.133, "longitude": 102.25, "state": "Kelantan"},
    {"id": "ngo-kt", "name": "Pahang Relief Unit", "type": "ngo", "latitude": 3.82, "longitude": 103.3, "state": "Pahang"},
    {"id": "ngo-jb", "name": "Johor Aid Network", "type": "ngo", "latitude": 1.51, "longitude": 103.76, "state": "Johor"},
    {"id": "ngo-sa", "name": "Selangor Care Hub", "type": "ngo", "latitude": 3.08, "longitude": 101.53, "state": "Selangor"},
    {"id": "sh-kk", "name": "Kuala Krai Shelter", "type": "shelter", "latitude": 5.54, "longitude": 102.18, "state": "Kelantan"},
    {"id": "sh-ktn", "name": "Kuantan Dewan Shelter", "type": "shelter", "latitude": 3.79, "longitude": 103.31, "state": "Pahang"},
    {"id": "sh-kl", "name": "KL Community Hall", "type": "shelter", "latitude": 3.15, "longitude": 101.69, "state": "Kuala Lumpur"},
    {"id": "sh-jb", "name": "JB Relief Centre", "type": "shelter", "latitude": 1.48, "longitude": 103.76, "state": "Johor"},
    {"id": "sh-ipoh", "name": "Ipoh Stadium Shelter", "type": "shelter", "latitude": 4.6, "longitude": 101.08, "state": "Perak"},
]

MISSIONS = [
    {"id": "m1", "location": "Kuala Krai, Kelantan", "task": "Food Distribution", "date": "23 July 2026", "filled": 10, "capacity": 20},
    {"id": "m2", "location": "Kuantan, Pahang", "task": "Evacuation Support", "date": "23 July 2026", "filled": 5, "capacity": 15},
    {"id": "m3", "location": "Johor Bahru, Johor", "task": "Clean-Up", "date": "24 July 2026", "filled": 8, "capacity": 20},
    {"id": "m4", "location": "Shah Alam, Selangor", "task": "Relief Center Support", "date": "24 July 2026", "filled": 6, "capacity": 10},
]

INVENTORY = [
    {"id": "food", "item": "Food Packs", "available": 800, "in_use": 200, "reserved": 150, "total": 1150, "icon": "package"},
    {"id": "boats", "item": "Boats", "available": 15, "in_use": 5, "reserved": 3, "total": 23, "icon": "boat"},
    {"id": "blankets", "item": "Blankets", "available": 350, "in_use": 100, "reserved": 50, "total": 500, "icon": "blanket"},
    {"id": "medical", "item": "Medical Kits", "available": 150, "in_use": 40, "reserved": 10, "total": 200, "icon": "kit"},
    {"id": "water", "item": "Water Bottles", "available": 1200, "in_use": 300, "reserved": 200, "total": 1700, "icon": "water"},
]

SEED_REPORTS = [
    {
        "id": "r1",
        "full_name": "Siti Aminah",
        "phone": "+60 13-222 1188",
        "location": "Shah Alam, Selangor",
        "disaster_type": "Flash Flood",
        "description": "Water rising near residential area. Families need evacuation support.",
        "latitude": 3.0733,
        "longitude": 101.5185,
        "created_at": "22 July 2026, 10:30 AM",
        "status": "New",
    }
]

SEED_NOTIFICATIONS = [
    {
        "id": "n1",
        "kind": "alert",
        "title": "High Flood Alert",
        "location": "Kuala Lumpur",
        "date": "22 July 2026",
        "time": "10:45 AM",
        "datetime_label": "22 July 2026, 10:45 AM",
        "description": "Heavy rainfall expected in Kuala Lumpur area. Please prepare evacuation and safety measures.",
        "unread": True,
        "meta": "Kuala Lumpur",
    },
    {
        "id": "n2",
        "kind": "report",
        "title": "New Emergency Report",
        "location": "Shah Alam, Selangor",
        "date": "22 July 2026",
        "time": "10:30 AM",
        "datetime_label": "22 July 2026, 10:30 AM",
        "description": "A new flash flood report was submitted from Shah Alam, Selangor.",
        "unread": True,
        "meta": "From: Shah Alam, Selangor",
    },
    {
        "id": "n3",
        "kind": "resource",
        "title": "Resource Request Approved",
        "location": "NGO Malaysia Warehouse",
        "date": "22 July 2026",
        "time": "09:20 AM",
        "datetime_label": "22 July 2026, 09:20 AM",
        "description": "Your request for Food Packs has been approved and is ready for dispatch.",
        "unread": False,
        "meta": "Food Packs - 200 units",
    },
]

FLOOD_TREND = [
    {"date": "16 Jul", "risk_index": 38},
    {"date": "17 Jul", "risk_index": 42},
    {"date": "18 Jul", "risk_index": 40},
    {"date": "19 Jul", "risk_index": 55},
    {"date": "20 Jul", "risk_index": 62},
    {"date": "21 Jul", "risk_index": 74},
    {"date": "22 Jul", "risk_index": 88},
]

REPORTS_BY_STATE = [
    {"name": "Kelantan", "value": 28, "color": "#14B8A6"},
    {"name": "Pahang", "value": 22, "color": "#F59E0B"},
    {"name": "Johor", "value": 18, "color": "#3B82F6"},
    {"name": "Selangor", "value": 16, "color": "#EF4444"},
    {"name": "Others", "value": 16, "color": "#8B5CF6"},
]

RESOURCE_DISTRIBUTION = [
    {"name": "Food", "value": 420, "color": "#14B8A6"},
    {"name": "Water", "value": 310, "color": "#F59E0B"},
    {"name": "Medical", "value": 180, "color": "#3B82F6"},
    {"name": "Shelter", "value": 260, "color": "#EF4444"},
]

MALAYSIA_CENTER = [4.2, 102.25]
KL_CENTER = [3.139, 101.6869]
