# Repeated filters are dropped

`/search?tag=python&tag=rust` only filters by `rust`.
`parse_query("tag=python&tag=rust")` returns `{'tag': ['rust']}`; it should
return `{'tag': ['python', 'rust']}`. Please fix `parse_query` so it follows
its documented rules.
