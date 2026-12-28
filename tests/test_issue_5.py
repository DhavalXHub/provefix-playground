# tests/test_issue_5.py
import pytest
from parcelkit.pricing import order_price

# The issue states that an order of exactly 10 parcels should receive a 15 % discount.
# The current implementation only applies the discount when the number of parcels
# is greater than BULK_FROM (10).  This test will fail with the buggy code and
# succeed once the condition is changed to `>= BULK_FROM`.

def test_exact_bulk_threshold_discount():
    # 10 parcels, each 500 g.  The expected price with a 15 % discount is:
    #   10 * parcel_price(500) = 10 * 610 = 6100
    #   15 % of 6100 = 915
    #   6100 - 915 = 5185
    assert order_price([500] * 10) == 5185
