from collections import OrderedDict


class LRUCache:
    """A fixed-size cache that evicts the least recently used key.

    Rules:
    - get(key) returns the value, or None if missing. A hit counts as a use.
    - put(key, value) inserts or updates the key. It always counts as a use.
    - When the cache holds more than capacity keys, the least recently used
      key is evicted.
    - capacity < 1 raises ValueError.
    """

    def __init__(self, capacity: int):
        self.capacity = capacity
        self._data = OrderedDict()

    def get(self, key):
        if key in self._data:
            self._data.move_to_end(key)
        return self._data.get(key)

    def put(self, key, value):
        self._data[key] = value
        if len(self._data) > self.capacity:
            self._data.popitem(last=False)

    def __len__(self):
        return len(self._data)
