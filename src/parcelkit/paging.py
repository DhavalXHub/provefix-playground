"""Splits long lists into numbered pages. The first page is page 1."""

from collections.abc import Sequence


def page_count(total: int, size: int) -> int:
    """Return how many pages are needed to show ``total`` items."""
    if size < 1:
        raise ValueError("size must be at least 1")
    return (total + size - 1) // size


def page[T](items: Sequence[T], number: int, size: int) -> Sequence[T]:
    """Return one page of items. A page after the last one is empty."""
    if number < 1:
        raise ValueError("pages start at 1")
    start = (number - 1) * size
    return items[start : start + size]
