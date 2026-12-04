import csv


def split_fields(line: str) -> list[str]:
    """Split one line of CSV text into its fields.

    Rules:
    - Fields are separated by commas.
    - A field wrapped in double quotes may contain commas.
    - Inside a quoted field, two double quotes ("") stand for one.
    - The quotes that wrap a field are not part of its value.
    - Empty fields are kept: 'a,,b' -> ['a', '', 'b'] and 'a,' -> ['a', ''].
    """
    return next(csv.reader([line]))
