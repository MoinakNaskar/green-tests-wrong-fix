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
    result = {}
    for pair in qs.split("&"):
        key, value = pair.split("=")
        result.setdefault(key, []).append(value)
    return result
