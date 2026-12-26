"""Amounts are whole cents, so that no money is lost to rounding."""


def format_cents(cents: int, currency: str = "EUR") -> str:
    """Return an amount such as ``12.50 EUR``."""
    sign = "-" if cents < 0 else ""
    whole, rest = divmod(abs(cents), 100)
    return f"{sign}{whole}.{rest:02d} {currency}"


def split_evenly(total: int, parts: int) -> list[int]:
    """Split an amount between ``parts`` people. The shares always add up to ``total``.

    When the amount does not divide evenly, the first shares are one cent larger.
    """
    if parts < 1:
        raise ValueError("parts must be at least 1")
    share = total // parts
    return [share + 1 if i < total % parts else share for i in range(parts)]
