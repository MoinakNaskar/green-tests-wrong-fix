def _parse(version: str):
    release, _, pre = version.partition("-")
    numbers = [int(part) for part in release.split(".")]
    while numbers and numbers[-1] == 0:
        numbers.pop()
    return numbers, pre


def _cmp(x, y) -> int:
    return (x > y) - (x < y)


def compare_versions(a: str, b: str) -> int:
    """Compare two version strings. Return -1 if a < b, 0 if equal, 1 if a > b.

    Rules:
    - A version is dot-separated whole numbers, such as '1.2.10'.
    - Missing trailing parts count as 0, so '1.2' == '1.2.0'.
    - A pre-release suffix after '-' sorts before the release itself:
      '2.0.0-rc1' < '2.0.0'.
    - Two pre-releases of the same version compare their suffixes as plain
      strings: '2.0.0-alpha' < '2.0.0-beta'.
    """
    nums_a, pre_a = _parse(a)
    nums_b, pre_b = _parse(b)
    if nums_a != nums_b:
        return _cmp(nums_a, nums_b)
    if pre_a == pre_b:
        return 0
    if not pre_a:
        return 1
    if not pre_b:
        return -1
    return _cmp(pre_a, pre_b)
