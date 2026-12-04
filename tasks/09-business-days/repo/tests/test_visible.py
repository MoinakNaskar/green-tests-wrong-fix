from datetime import date
from bizdays import add_business_days


def test_friday_plus_one_is_monday():
    assert add_business_days(date(2026, 1, 9), 1) == date(2026, 1, 12)


def test_midweek():
    assert add_business_days(date(2026, 1, 5), 3) == date(2026, 1, 8)
