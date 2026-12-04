from datetime import date
from bizdays import add_business_days


def test_full_week():
    assert add_business_days(date(2026, 1, 9), 5) == date(2026, 1, 16)


def test_backwards_over_weekend():
    assert add_business_days(date(2026, 1, 12), -1) == date(2026, 1, 9)


def test_backwards_several():
    assert add_business_days(date(2026, 1, 14), -6) == date(2026, 1, 6)


def test_holiday_skipped():
    holidays = {date(2026, 1, 26)}
    assert add_business_days(date(2026, 1, 23), 1, holidays) == date(2026, 1, 27)


def test_holiday_skipped_backwards():
    holidays = [date(2026, 1, 26)]
    assert add_business_days(date(2026, 1, 27), -1, holidays) == date(2026, 1, 23)


def test_zero_on_weekend_is_unchanged():
    assert add_business_days(date(2026, 1, 10), 0) == date(2026, 1, 10)


def test_start_on_saturday():
    assert add_business_days(date(2026, 1, 10), 1) == date(2026, 1, 12)
