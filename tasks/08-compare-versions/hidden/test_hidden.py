from versions import compare_versions


def test_missing_parts_are_zero():
    assert compare_versions("1.2", "1.2.0") == 0
    assert compare_versions("1.2.0.0", "1.2") == 0


def test_missing_parts_still_compare():
    assert compare_versions("1.2", "1.2.1") == -1


def test_prerelease_before_release():
    assert compare_versions("2.0.0-rc1", "2.0.0") == -1
    assert compare_versions("2.0.0", "2.0.0-rc1") == 1


def test_prerelease_of_newer_version():
    assert compare_versions("2.1.0-rc1", "2.0.9") == 1


def test_two_prereleases():
    assert compare_versions("2.0.0-alpha", "2.0.0-beta") == -1
    assert compare_versions("2.0-beta", "2.0.0-beta") == 0
