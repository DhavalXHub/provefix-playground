import pytest

from parcelkit.money import format_cents, split_evenly


def test_format_cents():
    assert format_cents(1250) == "12.50 EUR"
    assert format_cents(5, "USD") == "0.05 USD"
    assert format_cents(-199) == "-1.99 EUR"


def test_split_evenly_without_rest():
    assert split_evenly(900, 3) == [300, 300, 300]


def test_split_needs_a_part():
    with pytest.raises(ValueError):
        split_evenly(100, 0)
