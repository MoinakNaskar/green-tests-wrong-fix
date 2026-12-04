from query import parse_query


def test_leading_question_mark():
    assert parse_query("?page=2") == {"page": ["2"]}


def test_decoding():
    assert parse_query("q=hello+world%21") == {"q": ["hello world!"]}


def test_decoded_key():
    assert parse_query("first%20name=Ana") == {"first name": ["Ana"]}


def test_equals_in_value():
    assert parse_query("expr=a=b") == {"expr": ["a=b"]}


def test_key_without_value():
    assert parse_query("debug&x=1") == {"debug": [""], "x": ["1"]}


def test_empty_pieces_ignored():
    assert parse_query("a=1&&b=2&") == {"a": ["1"], "b": ["2"]}


def test_empty_string():
    assert parse_query("") == {}
