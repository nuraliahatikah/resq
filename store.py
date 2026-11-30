from __future__ import annotations

import json

from copy import deepcopy
from datetime import datetime
from uuid import uuid4
from sqlalchemy import select
from werkzeug.security import check_password_hash, generate_password_hash
from models import (
    User,
    ReportEmergency,
    Mission,
    MissionApplication,
)
from database import SessionLocal

from data.mock_data import (
    DEFAULT_PROFILE,
    INVENTORY,
    MISSIONS,
    SEED_NOTIFICATIONS,
    SEED_REPORTS,
)


from models import (
    Notification,
    ReportEmergency,
    ResourceRequest,
    User,
)


def _now_label() -> str:
    return datetime.now().strftime("%d %B %Y, %I:%M %p")


def parse_photo_paths(photo_path):
    if not photo_path:
        return []

    try:
        paths = json.loads(photo_path)

        if isinstance(paths, list):
            return paths

    except (json.JSONDecodeError, TypeError):
        pass

    # Backward compatibility with older single-photo reports
    return [photo_path]


class AppStore:
    def __init__(self) -> None:
        self.profile = deepcopy(DEFAULT_PROFILE)
        self.user: dict | None = None

        # These are currently application-level data.
        # We will move missions/inventory to PostgreSQL later.
        self.missions = deepcopy(MISSIONS)
        self.applied_mission_ids: list[str] = []
        self.inventory = deepcopy(INVENTORY)

        self._seed_database()

    # =========================================================
    # DATABASE SEEDING
    # =========================================================

    def _seed_database(self) -> None:
        with SessionLocal() as db:

            # Seed emergency reports
            if db.query(ReportEmergency).count() == 0:

                for item in SEED_REPORTS:

                    report = ReportEmergency(
                        full_name=item.get(
                            "full_name",
                            "RESQ User",
                        ),
                        phone=item.get(
                            "phone",
                            "",
                        ),
                        location=item.get(
                            "location",
                            "",
                        ),
                        disaster_type=item.get(
                            "disaster_type",
                            "Flood",
                        ),
                        description=item.get(
                            "description",
                            "",
                        ),
                        latitude=float(
                            item.get(
                                "latitude",
                                0,
                            )
                        ),
                        longitude=float(
                            item.get(
                                "longitude",
                                0,
                            )
                        ),
                        status=item.get(
                            "status",
                            "New",
                        ),
                    )

                    db.add(report)

            # Seed notifications
            if db.query(Notification).count() == 0:

                for item in SEED_NOTIFICATIONS:

                    notification = Notification(
                        kind=item.get(
                            "kind",
                            "report",
                        ),
                        title=item.get(
                            "title",
                            "",
                        ),
                        location=item.get(
                            "location",
                            "",
                        ),
                        description=item.get(
                            "description",
                            "",
                        ),
                        unread=item.get(
                            "unread",
                            True,
                        ),
                    )

                    db.add(notification)

            db.commit()

    # =========================================================
    # LOGIN
    # =========================================================

    def login(
        self,
        email: str,
        password: str,
        role: str,
    ) -> dict | None:

        with SessionLocal() as db:

            user = db.execute(
                select(User).where(
                    User.email == email
                )
            ).scalar_one_or_none()

            # Create account if it doesn't exist
            if user is None:

                role_label = (
                    "NGO Coordinator"
                    if role == "ngo"
                    else "Public Volunteer"
                )

                organization = (
                    "NGO Malaysia"
                    if role == "ngo"
                    else "RESQ Volunteer Network"
                )

                user = User(
                    email=email,
                    password_hash=generate_password_hash(
                        password
                    ),
                    role=role,
                    role_label=role_label,
                    organization=organization,
                    full_name="",
                    phone="",
                )

                db.add(user)
                db.commit()
                db.refresh(user)

            else:

                # Check password
                if not check_password_hash(
                    user.password_hash,
                    password,
                ):
                    return None

            self.profile.update(
                {
                    "email": user.email,
                    "role": user.role,
                    "role_label": user.role_label,
                    "organization": user.organization,
                    "full_name": user.full_name,
                    "phone": user.phone,
                }
            )

            self.user = deepcopy(
                self.profile
            )

            return self.user

    # =========================================================
    # LOGOUT
    # =========================================================

    def logout(self) -> None:
        self.user = None

    # =========================================================
    # EMERGENCY REPORTS
    # =========================================================

    @property
    def reports(self) -> list[dict]:

        with SessionLocal() as db:

            rows = db.execute(
                select(ReportEmergency).order_by(
                    ReportEmergency.created_at.desc()
                )
            ).scalars().all()

            return [
                {
                    "id": str(row.id),
                    "full_name": row.full_name,
                    "phone": row.phone,
                    "location": row.location,
                    "disaster_type": row.disaster_type,
                    "description": row.description,
                    "latitude": row.latitude,
                    "longitude": row.longitude,
                    "status": row.status,
                    "created_at": (
                        row.created_at.strftime(
                            "%d %B %Y, %I:%M %p"
                        )
                        if row.created_at
                        else ""
                    ),
                }
                for row in rows
            ]

    def add_report(self, payload: dict) -> dict:
        db = SessionLocal()

        try:
            report_db = ReportEmergency(
                full_name=payload["full_name"],
                phone=payload["phone"],
                location=payload["location"],
                disaster_type=payload.get("disaster_type", "Flood"),
                description=payload["description"],
                photo_path=payload.get("photo_path"),
                video_path=payload.get("video_path"),
                latitude=float(payload["latitude"]),
                longitude=float(payload["longitude"]),
                status="New",
            )

            db.add(report_db)
            db.commit()
            db.refresh(report_db)

            report = {
                "id": report_db.id,
                "full_name": report_db.full_name,
                "phone": report_db.phone,
                "location": report_db.location,
                "disaster_type": report_db.disaster_type,
                "description": report_db.description,
                "photo_path": report_db.photo_path,
                "photo_paths": parse_photo_paths(report_db.photo_path),
                "video_path": report_db.video_path,
                "latitude": report_db.latitude,
                "longitude": report_db.longitude,
                "status": report_db.status,
                "created_at": report_db.created_at,
            }

            self.reports.insert(0, report)

            self.notifications.insert(
                0,
                {
                    "id": str(uuid4()),
                    "kind": "report",
                    "title": "New Emergency Report",
                    "location": payload["location"],
                    "description": payload["description"],
                    "unread": True,
                    "meta": f"From: {payload['location']}",
                },
            )

            return report

        except Exception:
            db.rollback()
            raise

        finally:
            db.close()


    def get_database_reports(self) -> list[dict]:
        db = SessionLocal()

        try:
            reports = (
                db.query(ReportEmergency)
                .order_by(ReportEmergency.created_at.desc())
                .all()
            )

            return [
                {
                    "id": report.id,
                    "full_name": report.full_name,
                    "phone": report.phone,
                    "location": report.location,
                    "disaster_type": report.disaster_type,
                    "description": report.description,
                    "photo_path": report.photo_path,
                    "photo_paths": parse_photo_paths(report.photo_path),
                    "video_path": report.video_path,
                    "latitude": report.latitude,
                    "longitude": report.longitude,
                    "status": report.status,
                    "created_at": report.created_at,
                }
                for report in reports
            ]



        finally:
            db.close()

    def get_reports_by_state(self) -> list[dict]:
        reports = self.get_database_reports()

        state_counts = {}

        states = [
            "Johor",
            "Kedah",
            "Kelantan",
            "Melaka",
            "Negeri Sembilan",
            "Pahang",
            "Perak",
            "Perlis",
            "Penang",
            "Pulau Pinang",
            "Sabah",
            "Sarawak",
            "Selangor",
            "Terengganu",
            "Kuala Lumpur",
            "Putrajaya",
        ]

        for report in reports:
            location = report.get("location", "").strip()

            matched_state = "Other"

            for state in states:
                if state.lower() in location.lower():
                    matched_state = state
                    break

            state_counts[matched_state] = (
                state_counts.get(matched_state, 0) + 1
            )

        colors = [
            "#1769E8",
            "#22C55E",
            "#F59E0B",
            "#EF4444",
            "#8B5CF6",
            "#06B6D4",
        ]

        result = []

        for index, (state, count) in enumerate(
            sorted(
                state_counts.items(),
                key=lambda x: x[1],
                reverse=True,
            )
        ):
            result.append(
                {
                    "name": state,
                    "value": count,
                    "color": colors[index % len(colors)],
                }
            )

        return result

    # =========================================================
    # NOTIFICATIONS
    # =========================================================

    @property
    def notifications(self) -> list[dict]:

        with SessionLocal() as db:

            rows = db.execute(
                select(Notification).order_by(
                    Notification.created_at.desc()
                )
            ).scalars().all()

            return [
                {
                    "id": str(row.id),
                    "kind": row.kind,
                    "title": row.title,
                    "location": row.location,
                    "description": row.description,
                    "unread": row.unread,
                    "created_at": (
                        row.created_at.strftime(
                            "%d %B %Y, %I:%M %p"
                        )
                        if row.created_at
                        else ""
                    ),
                }
                for row in rows
            ]

    def mark_notification_read(
        self,
        notification_id: str,
    ) -> dict | None:

        try:
            notification_id = int(
                notification_id
            )
        except ValueError:
            return None

        with SessionLocal() as db:

            row = db.get(
                Notification,
                notification_id,
            )

            if row is None:
                return None

            row.unread = False

            db.commit()

            return {
                "id": str(row.id),
                "kind": row.kind,
                "title": row.title,
                "location": row.location,
                "description": row.description,
                "unread": row.unread,
            }

    # =========================================================
    # RESOURCE REQUESTS
    # =========================================================

    @property
    def resource_requests(self) -> list[dict]:

        with SessionLocal() as db:

            rows = db.execute(
                select(ResourceRequest).order_by(
                    ResourceRequest.created_at.desc()
                )
            ).scalars().all()

            return [
                {
                    "id": str(row.id),
                    "item": row.item,
                    "quantity": row.quantity,
                    "notes": row.notes,
                    "created_at": (
                        row.created_at.strftime(
                            "%d %B %Y, %I:%M %p"
                        )
                        if row.created_at
                        else ""
                    ),
                }
                for row in rows
            ]

    def request_resources(
        self,
        item: str,
        quantity: int,
        notes: str,
    ) -> dict:

        with SessionLocal() as db:

            request = ResourceRequest(
                item=item,
                quantity=quantity,
                notes=notes,
            )

            db.add(request)

            db.commit()

            db.refresh(request)

            return {
                "id": str(request.id),
                "item": request.item,
                "quantity": request.quantity,
                "notes": request.notes,
                "created_at": (
                    request.created_at.strftime(
                        "%d %B %Y, %I:%M %p"
                    )
                ),
            }

    # =========================================================
    # MISSIONS
    # =========================================================

    def apply_mission(
        self,
        mission_id: str,
    ) -> bool:

        if mission_id in self.applied_mission_ids:
            return False

        self.applied_mission_ids.append(
            mission_id
        )

        return True

    # =========================================================
    # PROFILE
    # =========================================================

    def update_profile(
        self,
        payload: dict,
    ) -> dict:

        self.profile.update(payload)

        if self.user:
            self.user = deepcopy(
                self.profile
            )

        with SessionLocal() as db:

            email = self.profile.get(
                "email"
            )

            if email:

                user = db.execute(
                    select(User).where(
                        User.email == email
                    )
                ).scalar_one_or_none()

                if user:

                    user.full_name = (
                        self.profile.get(
                            "full_name",
                            user.full_name,
                        )
                    )

                    user.phone = (
                        self.profile.get(
                            "phone",
                            user.phone,
                        )
                    )

                    user.address = self.profile.get(
                    "address",
                    user.address,
                )

                    user.organization = (
                        self.profile.get(
                            "organization",
                            user.organization,
                        )
                    )

                    user.role_label = (
                        self.profile.get(
                            "role_label",
                            user.role_label,
                        )
                    )

                    db.commit()

        return self.profile


store = AppStore()