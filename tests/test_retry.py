import pytest

from parcelkit.retry import retry_delays


def test_each_delay_doubles():
    assert retry_delays(4) == [1.0, 2.0, 4.0, 8.0]


def test_no_attempts():
    assert retry_delays(0) == []


def test_negative_attempts():
    with pytest.raises(ValueError):
        retry_delays(-1)
