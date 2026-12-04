import re

_PATTERN = re.compile(r"(?:(\d+)\s*h)?\s*(?:(\d+)\s*m)?\s*(?:(\d+)\s*s)?", re.IGNORECASE)


def parse_duration(text: str) -> int:
    """Parse a duration like '1h30m', '45s' or '2h 5m 10s' into seconds.

    Rules:
    - Units are h, m and s, in any letter case.
    - Each unit appears at most once, and always in the order h, m, s.
    - Whitespace between the parts, and around the whole string, is allowed.
    - A bare number with no unit is not allowed.
    - Empty or malformed input raises ValueError.
    """
    stripped = text.strip()
    match = _PATTERN.fullmatch(stripped)
    if not stripped or not match or not any(match.groups()):
        raise ValueError(f"bad duration: {text!r}")
    hours, minutes, seconds = match.groups()
    return int(hours or 0) * 3600 + int(minutes or 0) * 60 + int(seconds or 0)
