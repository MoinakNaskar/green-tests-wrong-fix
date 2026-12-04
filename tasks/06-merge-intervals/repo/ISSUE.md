# merge_intervals returns nonsense for unsorted input

`merge_intervals([[5, 8], [1, 3], [2, 4]])` returns `[[5, 3], [2, 4]]`.
It should return `[[1, 4], [5, 8]]`. Please fix `merge_intervals` so it
follows its documented rules.
