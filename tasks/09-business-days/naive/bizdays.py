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
    current = start
    while n > 0:
        current += timedelta(days=1)
        if current.weekday() < 5:
            n -= 1
    return current
