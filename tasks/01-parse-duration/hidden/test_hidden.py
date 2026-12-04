import pytest
from duration import parse_duration


def test_all_three_units_with_spaces():
    assert parse_duration("2h 5m 10s") == 7510


def test_surrounding_whitespace():
    assert parse_duration("  45s ") == 45


def test_upper_case_units():
    assert parse_duration("1H30M") == 5400


@pytest.mark.parametrize("bad", ["", "   ", "10", "5m1h", "1h1h", "1x", "h"])
def test_malformed_raises(bad):
    with pytest.raises(ValueError):
        parse_duration(bad)
