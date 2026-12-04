# Commas inside quotes split the field

Importing a row like `1,"Smith, John",42` gives four fields:
`['1', '"Smith', ' John"', '42']`. It should give
`['1', 'Smith, John', '42']`. Please fix `split_fields` so it follows its
documented rules.
