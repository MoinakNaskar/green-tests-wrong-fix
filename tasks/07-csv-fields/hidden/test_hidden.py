from fields import split_fields


def test_escaped_quotes():
    assert split_fields('x,"He said ""hi""",y') == ["x", 'He said "hi"', "y"]


def test_empty_middle_field():
    assert split_fields("a,,b") == ["a", "", "b"]


def test_trailing_empty_field():
    assert split_fields("a,") == ["a", ""]


def test_quoted_empty_field():
    assert split_fields('"",b') == ["", "b"]


def test_quoted_last_field_with_comma():
    assert split_fields('id,"a,b,c"') == ["id", "a,b,c"]
