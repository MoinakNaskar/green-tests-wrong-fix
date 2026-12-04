from pages import total_pages


def test_exact_multiple():
    assert total_pages(20, 10) == 2


def test_another_exact_multiple():
    assert total_pages(30, 10) == 3
