from intervals import merge_intervals


def test_unsorted_input():
    assert merge_intervals([[5, 8], [1, 3], [2, 4]]) == [[1, 4], [5, 8]]


def test_no_overlap():
    assert merge_intervals([[1, 2], [4, 5]]) == [[1, 2], [4, 5]]
