from __future__ import annotations

from copy import deepcopy
from datetime import datetime
from uuid import uuid4

from data.mock_data import DEFAULT_PROFILE, INVENTORY, MISSIONS, SEED_NOTIFICATIONS, SEED_REPORTS


def _now_label() -> str:
    return datetime.now().strftime("22 July 2026, %I:%M %p")


class AppStore:
    def __init__(self) -> None:
        self.profile = deepcopy(DEFAULT_PROFILE)
        self.user: dict | None = None
        self.reports = deepcopy(SEED_REPORTS)
        self.missions = deepcopy(MISSIONS)
        self.applied_mission_ids: list[str] = []
        self.notifications = deepcopy(SEED_NOTIFICATIONS)
        self.inventory = deepcopy(INVENTORY)
        self.resource_requests: list[dict] = []

    def login(self, email: str, role: str) -> dict:
        self.profile.update(
            {
                "email": email,
                "role": role,
                "role_label": "NGO Coordinator" if role == "ngo" else "Public Volunteer",
                "organization": "NGO Malaysia" if role == "ngo" else "RESQ Volunteer Network",
            }
        )
        self.user = deepcopy(self.profile)
        return self.user

    def logout(self) -> None:
        self.user = None

    def add_report(self, payload: dict) -> dict:
        created_at = _now_label()
        report = {
            "id": str(uuid4()),
            "status": "New",
            "created_at": created_at,
            **payload,
        }
        self.reports.insert(0, report)
        self.notifications.insert(
            0,
            {
                "id": str(uuid4()),
                "kind": "report",
                "title": "New Emergency Report",
                "location": payload["location"],
                "date": "22 July 2026",
                "time": created_at.split(", ")[-1],
                "datetime_label": created_at,
                "description": payload["description"],
                "unread": True,
                "meta": f"From: {payload['location']}",
            },
        )
        return report

    def apply_mission(self, mission_id: str) -> bool:
        if mission_id in self.applied_mission_ids:
            return False
        self.applied_mission_ids.append(mission_id)
        return True

    def mark_notification_read(self, notification_id: str) -> dict | None:
        selected = None
        for item in self.notifications:
            if item["id"] == notification_id:
                item["unread"] = False
                selected = item
        return selected

    def request_resources(self, item: str, quantity: int, notes: str) -> dict:
        request = {
            "id": str(uuid4()),
            "item": item,
            "quantity": quantity,
            "notes": notes,
            "created_at": _now_label(),
        }
        self.resource_requests.insert(0, request)
        for row in self.inventory:
            if row["item"] == item:
                row["reserved"] += quantity
                row["available"] = max(0, row["available"] - quantity)
        return request

    def update_profile(self, payload: dict) -> dict:
        self.profile.update(payload)
        if self.user:
            self.user = deepcopy(self.profile)
        return self.profile


store = AppStore()
