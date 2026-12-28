
from parcelkit.pricing import order_price


def test_exact_bulk_threshold_has_discount():
    """An order of exactly 10 parcels should receive the 15% bulk discount."""
    weights = [500] * 10
    # 10 parcels each 500g: each parcel costs 610 cents (BASE_PRICE + 1*PRICE_PER_KILO)
    # Total before discount: 10 * 610 = 6100
    # 15% discount: 6100 * 0.15 = 915
    # Expected total after discount: 6100 - 915 = 5185
    assert order_price(weights) == 5185
