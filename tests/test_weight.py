import pytest

from parcelkit.weight import format_weight, parse_weight


def test_parse_weight():
    assert parse_weight("500 g") == 500
    assert parse_weight("1.5 KG") == 1500


def test_unknown_unit():
    with pytest.raises(ValueError, match="unknown unit: lb"):
        parse_weight("3 lb")


def test_format_weight():
    assert format_weight(750) == "750 g"
    assert format_weight(1250) == "1.25 kg"
