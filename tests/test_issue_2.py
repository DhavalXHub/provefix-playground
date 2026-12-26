# tests/test_issue_2.py
import pytest

from parcelkit.money import split_evenly


def test_split_evenly_with_remainder():
    """When the total cannot be divided evenly, the first shares should be one cent larger."""
    assert split_evenly(100, 3) == [34, 33, 33]
