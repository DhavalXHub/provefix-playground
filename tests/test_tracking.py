import pytest

from parcelkit.tracking import Status, is_final, parse_status


def test_parse_status_ignores_case():
    assert parse_status("Delivered") is Status.DELIVERED
    assert parse_status("IN TRANSIT") is Status.IN_TRANSIT


def test_unknown_status():
    with pytest.raises(ValueError, match="unknown status: 'lost'"):
        parse_status("lost")


def test_is_final():
    assert is_final(Status.RETURNED)
    assert not is_final(Status.CREATED)
