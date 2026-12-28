"""Tracking statuses, as they arrive from carriers."""

from enum import Enum


class Status(Enum):
    CREATED = "created"
    IN_TRANSIT = "in transit"
    DELIVERED = "delivered"
    RETURNED = "returned"


FINAL = {Status.DELIVERED, Status.RETURNED}


def parse_status(text: str) -> Status:
    """Read a carrier's status text. Upper and lower case do not matter."""
    try:
        return Status(text.strip().lower())
    except ValueError:
        raise ValueError(f"unknown status: {text!r}") from None


def is_final(status: Status) -> bool:
    return status in FINAL
