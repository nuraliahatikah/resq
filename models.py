from datetime import datetime

from sqlalchemy import (
    Boolean,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    String,
    Text,
    UniqueConstraint,
)

from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True
    )

    email: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        nullable=False
    )

    # Store a HASHED password, never the actual password
    password_hash: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    role: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    full_name: Mapped[str] = mapped_column(
        String(255),
        default=""
    )

    phone: Mapped[str] = mapped_column(
        String(50),
        default=""
    )

    address: Mapped[str] = mapped_column(
        String(255),
        default="",
        nullable=False
    )

    organization: Mapped[str] = mapped_column(
        String(255),
        default=""
    )

    role_label: Mapped[str] = mapped_column(
        String(100),
        default=""
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow
    )


class ReportEmergency(Base):
    __tablename__ = "reports_emergency"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True
    )

    full_name: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    phone: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    location: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    disaster_type: Mapped[str] = mapped_column(
        String(100),
        default="Flood"
    )

    description: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    # Uploaded evidence
    photo_path: Mapped[str | None] = mapped_column(
        String(500),
        nullable=True
    )

    video_path: Mapped[str | None] = mapped_column(
        String(500),
        nullable=True
    )

    latitude: Mapped[float] = mapped_column(
        Float,
        nullable=False
    )

    longitude: Mapped[float] = mapped_column(
        Float,
        nullable=False
    )

    status: Mapped[str] = mapped_column(
        String(50),
        default="New"
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow
    )


class ResourceRequest(Base):
    __tablename__ = "resource_requests"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    requester_id: Mapped[int | None] = mapped_column(
        ForeignKey("users.id"),
        nullable=True,
        index=True
    )

    supplier_id: Mapped[int | None] = mapped_column(
        ForeignKey("users.id"),
        nullable=True,
        index=True
    )

    reviewed_by: Mapped[int | None] = mapped_column(
        ForeignKey("users.id"),
        nullable=True
    )

    item: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    quantity: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    notes: Mapped[str] = mapped_column(
        Text,
        default=""
    )

    status: Mapped[str] = mapped_column(
        String(30),
        default="Pending",
        nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow
    )


class Notification(Base):
    __tablename__ = "notifications"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True
    )
    user_id: Mapped[int | None] = mapped_column(
        ForeignKey("users.id"),
        nullable=True,
        index=True
    )

    kind: Mapped[str] = mapped_column(
        String(50),
        default="report"
    )

    title: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    location: Mapped[str] = mapped_column(
        String(255),
        default=""
    )

    description: Mapped[str] = mapped_column(
        Text,
        default=""
    )

    unread: Mapped[bool] = mapped_column(
        Boolean,
        default=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow
    )


class Mission(Base):
    __tablename__ = "missions"

    id: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True
    )
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    location: Mapped[str] = mapped_column(String(255), nullable=False)
    latitude: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
        default=None
    )

    longitude: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
        default=None
    )
    task: Mapped[str] = mapped_column(Text, nullable=False)
    mission_date: Mapped[str] = mapped_column(String(50), nullable=False)
    capacity: Mapped[int] = mapped_column(Integer, nullable=False)
    organization: Mapped[str] = mapped_column(
        String(255), default="NGO Malaysia"
    )
    status: Mapped[str] = mapped_column(String(30), default="Available")
    created_by: Mapped[int] = mapped_column(Integer, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow
    )


class MissionApplication(Base):
    __tablename__ = "mission_applications"

    id: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True
    )
    mission_id: Mapped[int] = mapped_column(
        Integer, nullable=False, index=True
    )
    volunteer_id: Mapped[int] = mapped_column(
        Integer, nullable=False, index=True
    )
    status: Mapped[str] = mapped_column(
        String(30), default="Applied"
    )
    applied_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow
    )


class InventoryItem(Base):
    __tablename__ = "inventory_items"

    __table_args__ = (
        UniqueConstraint(
            "user_id",
            "item",
            name="uq_inventory_user_item"
        ),
    )

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    user_id: Mapped[int | None] = mapped_column(
        ForeignKey("users.id"),
        nullable=True,
        index=True
    )

    item: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    available: Mapped[int] = mapped_column(
        Integer,
        default=0,
        nullable=False
    )

    in_use: Mapped[int] = mapped_column(
        Integer,
        default=0,
        nullable=False
    )

    reserved: Mapped[int] = mapped_column(
        Integer,
        default=0,
        nullable=False
    )

    icon: Mapped[str] = mapped_column(
        String(50),
        default="package",
        nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow
    )

    @property
    def total(self) -> int:
        return self.available + self.in_use + self.reserved

    
class Facility(Base):
    __tablename__ = "facilities"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    external_id: Mapped[str | None] = mapped_column(
        String(150),
        nullable=True
    )

    name: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    facility_type: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
        index=True
    )

    state: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    district: Mapped[str] = mapped_column(
        String(100),
        default=""
    )

    address: Mapped[str] = mapped_column(
        Text,
        default=""
    )

    phone: Mapped[str] = mapped_column(
    String(100),
    default=""
)

    latitude: Mapped[float | None] = mapped_column(
        Float,
        nullable=True
    )

    longitude: Mapped[float | None] = mapped_column(
        Float,
        nullable=True
    )

    status: Mapped[str] = mapped_column(
        String(50),
        default="Active"
    )

    source: Mapped[str] = mapped_column(
        String(100),
        default="Manual"
    )

    source_url: Mapped[str] = mapped_column(
        String(500),
        default=""
    )

    last_verified_at: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow
    )

