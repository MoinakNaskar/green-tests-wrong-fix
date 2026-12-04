def split_amount(total_cents: int, n: int) -> list[int]:
    """Split an amount of money, in cents, into n parts.

    Rules:
    - The parts add up to exactly total_cents.
    - No two parts differ by more than 1 cent.
    - Larger parts come first.
    - n < 1 or total_cents < 0 raises ValueError.
    """
    if n < 1 or total_cents < 0:
        raise ValueError("n must be >= 1 and total_cents >= 0")
    base, extra = divmod(total_cents, n)
    return [base + 1] * extra + [base] * (n - extra)
