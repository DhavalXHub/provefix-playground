
from parcelkit.weight import parse_weight


def test_parse_weight_no_space():
    # The function should accept a weight string without a space between the number and unit.
    assert parse_weight("500g") == 500
