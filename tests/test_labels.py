import pytest

from parcelkit.labels import address_block, shorten


def test_short_text_stays():
    assert shorten("Mara Lind", 20) == "Mara Lind"


def test_long_text_ends_with_dots():
    assert shorten("Warehouse number seven", 9).endswith("...")


def test_width_too_small():
    with pytest.raises(ValueError):
        shorten("Mara", 2)


def test_address_block():
    assert address_block("Mara Lind", "Kaj 4", "Malmo", "se") == "Mara Lind\nKaj 4\nMalmo\nSE"
    assert address_block("Mara Lind", "Kaj 4", "Malmo") == "Mara Lind\nKaj 4\nMalmo"
