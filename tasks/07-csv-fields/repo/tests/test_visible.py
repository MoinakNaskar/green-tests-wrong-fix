from fields import split_fields


def test_simple_line():
    assert split_fields("a,b,c") == ["a", "b", "c"]


def test_quoted_comma():
    assert split_fields('1,"Smith, John",42') == ["1", "Smith, John", "42"]
