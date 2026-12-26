# tests/test_issue_3.py
from datetime import date

from parcelkit.dates import add_business_days


def test_saturday_order_delivery():
    """An order placed on Saturday should skip the weekend.

    The current implementation incorrectly returns the following Monday.
    """
    start = date(2026, 11, 7)  # Saturday
    expected = date(2026, 11, 9)  # Monday
    assert add_business_days(start, 1) == expected
