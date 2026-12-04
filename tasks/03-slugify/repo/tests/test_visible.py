from slug import slugify


def test_plain_title():
    assert slugify("Hello, World!") == "hello-world"


def test_accented_title():
    assert slugify("Café Society") == "cafe-society"
