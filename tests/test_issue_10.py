
from parcelkit.labels import shorten


def test_shortening_with_exact_width():
    # The width is 12, so the result must be at most 12 characters,
    # including the three dots. The correct shortened form is
    # "Warehouse..." (9 characters + 3 dots = 12).
    assert shorten("Warehouse number seven", 12) == "Warehouse..."
