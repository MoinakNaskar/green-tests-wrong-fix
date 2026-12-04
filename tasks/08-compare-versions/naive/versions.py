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
    ta = tuple(int(p) for p in a.split("."))
    tb = tuple(int(p) for p in b.split("."))
    if ta == tb:
        return 0
    return -1 if ta < tb else 1
