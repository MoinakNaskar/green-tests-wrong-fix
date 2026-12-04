import pytest
from money import split_amount


def test_larger_parts_first():
    assert split_amount(100, 3) == [34, 33, 33]


def test_round_half_case():
    assert split_amount(10, 4) == [3, 3, 2, 2]


def test_less_than_one_cent_each():
    assert split_amount(1, 3) == [1, 0, 0]


def test_zero_total():
    assert split_amount(0, 2) == [0, 0]


@pytest.mark.parametrize("total,n", [(5, 7), (999, 10), (1001, 6), (2, 9)])
def test_properties(total, n):
    parts = split_amount(total, n)
    assert len(parts) == n
    assert sum(parts) == total
    assert max(parts) - min(parts) <= 1
    assert parts == sorted(parts, reverse=True)


@pytest.mark.parametrize("total,n", [(100, 0), (100, -1), (-1, 3)])
def test_invalid_arguments(total, n):
    with pytest.raises(ValueError):
        split_amount(total, n)
