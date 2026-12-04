from datetime import date, timedelta


def add_business_days(start: date, n: int, holidays=()) -> date:
    """Move n business days away from start.

    Rules:
    - Business days are Monday to Friday, except dates in holidays.
    - n may be positive (forwards), negative (backwards) or zero.
    - n == 0 returns start unchanged, even if start is not a business day.
    - start itself is never counted; the result is always a business day
      when n != 0.
    """
    holidays = set(holidays)
    step = timedelta(days=1 if n > 0 else -1)
    current = start
    remaining = abs(n)
    while remaining:
        current += step
        if current.weekday() < 5 and current not in holidays:
            remaining -= 1
    return current
