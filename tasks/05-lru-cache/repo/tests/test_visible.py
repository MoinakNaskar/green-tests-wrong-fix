from lru import LRUCache


def test_get_refreshes_key():
    cache = LRUCache(2)
    cache.put("a", 1)
    cache.put("b", 2)
    cache.get("a")
    cache.put("c", 3)
    assert cache.get("a") == 1
    assert cache.get("b") is None


def test_missing_key():
    assert LRUCache(1).get("nope") is None
