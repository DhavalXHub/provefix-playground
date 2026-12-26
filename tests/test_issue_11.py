
from parcelkit.retry import retry_delays


def test_retry_delays_respects_longest():
    # The function should never return a delay longer than the `longest` parameter.
    # For 7 attempts with default parameters, the expected delays are:
    # [1.0, 2.0, 4.0, 8.0, 16.0, 30.0, 30.0]
    expected = [1.0, 2.0, 4.0, 8.0, 16.0, 30.0, 30.0]
    assert retry_delays(7) == expected
