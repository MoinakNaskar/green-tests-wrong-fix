import pytest
from pages import total_pages


def test_partial_last_page():
    assert total_pages(21, 10) == 3


def test_fewer_items_than_a_page():
    assert total_pages(5, 10) == 1


def test_zero_items():
    assert total_pages(0, 10) == 0


def test_one_per_page():
    assert total_pages(7, 1) == 7


@pytest.mark.parametrize("count,per_page", [(10, 0), (10, -5), (-1, 10)])
def test_invalid_arguments(count, per_page):
    with pytest.raises(ValueError):
        total_pages(count, per_page)
