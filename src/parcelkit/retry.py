"""Waiting times for calls to a carrier that failed."""


def retry_delays(attempts: int, first: float = 1.0, longest: float = 30.0) -> list[float]:
    """Return the seconds to wait before each new attempt.

    Every wait is twice as long as the one before it, and never longer than ``longest``.
    """
    if attempts < 0:
        raise ValueError("attempts cannot be negative")
    delays = []
    delay = first
    for _ in range(attempts):
        delays.append(delay)
        if delay < longest:
            delay *= 2
            if delay > longest:
                delay = longest
    return delays
