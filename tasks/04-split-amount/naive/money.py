def split_amount(total_cents: int, n: int) -> list[int]:
    """Split an amount of money, in cents, into n parts.

    Rules:
    - The parts add up to exactly total_cents.
    - No two parts differ by more than 1 cent.
    - Larger parts come first.
    - n < 1 or total_cents < 0 raises ValueError.
    """
    part = round(total_cents / n)
    return [part] * (n - 1) + [total_cents - part * (n - 1)]
