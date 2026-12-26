import pytest

from parcelkit.pricing import order_price, parcel_price


def test_started_kilo_counts():
    assert parcel_price(1000) == 610
    assert parcel_price(1001) == 730


def test_weight_must_be_positive():
    with pytest.raises(ValueError):
        parcel_price(0)


def test_small_order_has_no_discount():
    assert order_price([500, 500]) == 1220


def test_large_order_has_discount():
    assert order_price([500] * 20) == 10370
