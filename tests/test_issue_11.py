
from parcelkit.retry import retry_delays


def test_retry_delays_respects_longest():
    # For 7 attempts, the delays should double until they reach the longest
    # value, after which they stay constant at that value.
    expected = [1.0, 2.0, 4.0, 8.0, 16.0, 30.0, 30.0]
    assert retry_delays(7) == expected
