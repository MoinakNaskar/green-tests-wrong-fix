from query import parse_query


def test_repeated_key():
    assert parse_query("tag=python&tag=rust") == {"tag": ["python", "rust"]}


def test_two_keys():
    assert parse_query("x=1&y=2") == {"x": ["1"], "y": ["2"]}
