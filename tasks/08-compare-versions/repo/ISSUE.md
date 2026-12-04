# 1.10 is treated as older than 1.9

The updater refuses to upgrade from 1.9 to 1.10 because
`compare_versions("1.10", "1.9")` returns -1. It should return 1. Please fix
`compare_versions` so it follows its documented rules.
