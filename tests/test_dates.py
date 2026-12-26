from datetime import date

import pytest

from parcelkit.dates import add_business_days, is_business_day


def test_is_business_day():
    assert is_business_day(date(2026, 11, 6))
    assert not is_business_day(date(2026, 11, 7))


def test_add_days_inside_a_week():
    assert add_business_days(date(2026, 11, 2), 3) == date(2026, 11, 5)


def test_add_days_over_a_weekend():
    assert add_business_days(date(2026, 11, 5), 2) == date(2026, 11, 9)


def test_add_two_weeks():
    assert add_business_days(date(2026, 11, 4), 10) == date(2026, 11, 18)


def test_negative_days():
    with pytest.raises(ValueError):
        add_business_days(date(2026, 11, 2), -1)
