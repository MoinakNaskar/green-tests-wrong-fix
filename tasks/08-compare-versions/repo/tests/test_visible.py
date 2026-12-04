from versions import compare_versions


def test_double_digit_minor():
    assert compare_versions("1.10", "1.9") == 1
    assert compare_versions("1.9", "1.10") == -1


def test_equal():
    assert compare_versions("2.3.4", "2.3.4") == 0
