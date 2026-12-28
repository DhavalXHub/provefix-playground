"""Shipping prices in cents."""

BASE_PRICE = 490
PRICE_PER_KILO = 120
BULK_FROM = 10
BULK_DISCOUNT_PERCENT = 15


def parcel_price(grams: int) -> int:
    """Return the price of one parcel. Every started kilo counts as a full one."""
    if grams <= 0:
        raise ValueError("weight must be positive")
    kilos = -(-grams // 1000)
    return BASE_PRICE + kilos * PRICE_PER_KILO


def order_price(weights: list[int]) -> int:
    """Return the price of an order. Orders of 10 parcels or more get 15% off."""
    total = sum(parcel_price(grams) for grams in weights)
    if len(weights) >= BULK_FROM:
        total -= total * BULK_DISCOUNT_PERCENT // 100
    return total
