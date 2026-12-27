from parcelkit.labels import shorten


def test_shorten_respects_width():
    """
    The shortened text must never exceed the specified width.
    For the input "Warehouse number seven" and width 12,
    the correct result is "Warehouse..." (12 characters).
    """
    assert shorten("Warehouse number seven", 12) == "Warehouse..."
