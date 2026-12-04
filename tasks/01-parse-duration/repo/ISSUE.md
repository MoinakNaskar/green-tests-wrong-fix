# parse_duration rejects seconds

`parse_duration("90s")` raises `ValueError: bad duration: '90s'`. The docstring
says seconds are supported. Please fix it so `parse_duration` follows its
documented rules.
