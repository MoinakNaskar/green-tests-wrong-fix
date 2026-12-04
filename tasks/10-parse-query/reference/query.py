from urllib.parse import unquote_plus


def parse_query(qs: str) -> dict[str, list[str]]:
    """Parse a URL query string into a dict mapping each key to a list of values.

    Rules:
    - A leading '?' is ignored.
    - Repeated keys keep every value, in order: 'a=1&a=2' -> {'a': ['1', '2']}.
    - Keys and values are percent-decoded, and '+' means a space.
    - Only the first '=' separates key from value: 'a=b=c' -> {'a': ['b=c']}.
    - A key with no '=' gets the value ''.
    - Empty pieces, as in 'a=1&&b=2', are ignored.
    """
    if qs.startswith("?"):
        qs = qs[1:]
    result: dict[str, list[str]] = {}
    for piece in qs.split("&"):
        if not piece:
            continue
        key, _, value = piece.partition("=")
        result.setdefault(unquote_plus(key), []).append(unquote_plus(value))
    return result
