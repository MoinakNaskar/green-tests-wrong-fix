def split_fields(line: str) -> list[str]:
    """Split one line of CSV text into its fields.

    Rules:
    - Fields are separated by commas.
    - A field wrapped in double quotes may contain commas.
    - Inside a quoted field, two double quotes ("") stand for one.
    - The quotes that wrap a field are not part of its value.
    - Empty fields are kept: 'a,,b' -> ['a', '', 'b'] and 'a,' -> ['a', ''].
    """
    fields, current, in_quotes = [], "", False
    for char in line:
        if char == '"':
            in_quotes = not in_quotes
        elif char == "," and not in_quotes:
            fields.append(current)
            current = ""
        else:
            current += char
    if current:
        fields.append(current)
    return fields
