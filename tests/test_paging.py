import pytest

from parcelkit.paging import page, page_count


def test_page_count():
    assert page_count(20, 10) == 2
    assert page_count(0, 10) == 0


def test_page():
    assert page([1, 2, 3, 4, 5], 2, 2) == [3, 4]
    assert page([1, 2, 3, 4, 5], 3, 2) == [5]
    assert page([1, 2, 3, 4, 5], 9, 2) == []


def test_pages_start_at_one():
    with pytest.raises(ValueError):
        page([1], 0, 10)
