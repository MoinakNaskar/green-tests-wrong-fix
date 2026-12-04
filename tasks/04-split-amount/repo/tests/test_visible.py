from money import split_amount


def test_parts_add_up():
    assert sum(split_amount(100, 3)) == 100


def test_even_split():
    assert split_amount(90, 3) == [30, 30, 30]
