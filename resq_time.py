from datetime import datetime, timedelta, timezone


MALAYSIA_TZ = timezone(timedelta(hours=8), name="MYT")
UTC = timezone.utc


def to_malaysia(value: datetime) -> datetime:
    """Convert a UTC database timestamp to Malaysia time (UTC+8)."""
    if value.tzinfo is None:
        value = value.replace(tzinfo=UTC)
    return value.astimezone(MALAYSIA_TZ)


def format_malaysia(value: datetime | None, date_format: str = "%d %B %Y, %I:%M %p") -> str:
    if value is None:
        return ""
    return to_malaysia(value).strftime(date_format)
