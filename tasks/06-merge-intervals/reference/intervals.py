def merge_intervals(intervals: list[list[int]]) -> list[list[int]]:
    """Merge overlapping closed intervals given as [start, end] pairs.

    Rules:
    - Input may be in any order. Output is sorted by start.
    - Intervals that only touch (one ends where the next starts) are merged.
    - An interval inside another is absorbed by it.
    - The input list, and the pairs in it, are not modified.
    """
    result = []
    for start, end in sorted(intervals):
        if result and start <= result[-1][1]:
            result[-1][1] = max(result[-1][1], end)
        else:
            result.append([start, end])
    return result
