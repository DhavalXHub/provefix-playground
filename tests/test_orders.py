from parcelkit.orders import Order, read_orders, total_grams

TEXT = """number,customer,grams
A-1, Mara Lind, 500
A-2, Jon Berg, 1250

"""


def test_read_orders():
    assert read_orders(TEXT) == [Order("A-1", "Mara Lind", 500), Order("A-2", "Jon Berg", 1250)]


def test_only_a_header():
    assert read_orders("number,customer,grams\n") == []


def test_total_grams():
    assert total_grams(read_orders(TEXT)) == 1750
