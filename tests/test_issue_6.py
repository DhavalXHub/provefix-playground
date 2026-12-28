from parcelkit.orders import Order, read_orders

# Test that read_orders correctly handles a customer name containing a comma.
# The shop exports names with a comma in quotes, as CSV files normally do.
TEXT = """number,customer,grams
A-7,"Lind, Mara",500
"""

def test_read_orders_with_comma_in_name():
    # The expected order has the customer name "Lind, Mara".
    expected = [Order("A-7", "Lind, Mara", 500)]
    assert read_orders(TEXT) == expected
