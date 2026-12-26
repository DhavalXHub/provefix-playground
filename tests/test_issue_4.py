
from parcelkit.tracking import Status, parse_status


def test_parse_status_ignores_whitespace():
    # Trailing space
    assert parse_status("Delivered ") is Status.DELIVERED
    # Leading space
    assert parse_status("  in transit") is Status.IN_TRANSIT
    # Both leading and trailing
    assert parse_status("  returned  ") is Status.RETURNED
