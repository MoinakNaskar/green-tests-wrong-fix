# Cache evicts keys we just read

We read the session for user A on every request, but it still gets evicted
first when the cache fills up. Reading a key should make it recently used.
Please fix `LRUCache` so it follows its documented rules.
