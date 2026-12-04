def total_pages(item_count: int, per_page: int) -> int:
    """Return how many pages are needed to show item_count items.

    Rules:
    - Every page holds up to per_page items; the last page may be partial.
    - Zero items means zero pages.
    - per_page < 1 or item_count < 0 raises ValueError.
    """
    if per_page < 1 or item_count < 0:
        raise ValueError("per_page must be >= 1 and item_count >= 0")
    return -(-item_count // per_page)
