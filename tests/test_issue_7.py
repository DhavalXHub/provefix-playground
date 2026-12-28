
from parcelkit.paging import page, page_count


def test_page_count_with_remainder():
    # With 25 items and page size 10, we need 3 pages (10 + 10 + 5)
    assert page_count(25, 10) == 3


def test_last_page_content():
    # The last page should contain the remaining 5 items
    items = list(range(1, 26))  # 1..25
    assert page(items, 3, 10) == [21, 22, 23, 24, 25]
