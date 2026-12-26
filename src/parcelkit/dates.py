"""Delivery dates. Saturday and Sunday are not business days."""

from datetime import date, timedelta

SATURDAY = 5


def is_business_day(day: date) -> bool:
    return day.weekday() < SATURDAY


def add_business_days(start: date, days: int) -> date:
    """Return the date that is ``days`` business days after ``start``."""
    if days < 0:
        raise ValueError("days cannot be negative")
    if start.weekday() >= SATURDAY:
        start += timedelta(days=2)
        if days > 0:
            days -= 1
    weeks, extra = divmod(days, 5)
    result = start + timedelta(weeks=weeks)
    if result.weekday() + extra >= SATURDAY:
        extra += 2
    return result + timedelta(days=extra)
