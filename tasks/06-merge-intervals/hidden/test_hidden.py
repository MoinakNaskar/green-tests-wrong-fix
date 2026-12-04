import copy
from intervals import merge_intervals


def test_touching_intervals_merge():
    assert merge_intervals([[1, 3], [3, 5]]) == [[1, 5]]


def test_nested_interval_absorbed():
    assert merge_intervals([[1, 10], [2, 3]]) == [[1, 10]]


def test_nested_then_more():
    assert merge_intervals([[1, 10], [2, 3], [9, 12]]) == [[1, 12]]


def test_empty():
    assert merge_intervals([]) == []


def test_input_not_modified():
    data = [[6, 9], [1, 4], [3, 7]]
    before = copy.deepcopy(data)
    merge_intervals(data)
    assert data == before
