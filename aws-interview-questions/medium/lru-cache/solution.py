"""
LRU Cache (LeetCode 146)

Design a data structure that follows the constraints of a Least Recently Used
(LRU) cache.

Implement the LRUCache class:
- LRUCache(int capacity) initializes the LRU cache with positive capacity.
- int get(int key) returns the value of the key if it exists, otherwise -1.
- void put(int key, int value) updates the value of the key if it exists.
  Otherwise, add the key-value pair to the cache. If the number of keys
  exceeds the capacity, evict the least recently used key.

The functions get and put must each run in O(1) average time complexity.

Time Complexity: O(1) for get and put
Space Complexity: O(capacity)
"""

from collections import OrderedDict


class LRUCache:
    def __init__(self, capacity: int):
        self._capacity = capacity
        self._cache = OrderedDict()

    def get(self, key: int) -> int:
        if key not in self._cache:
            return -1
        # Move the accessed key to the end (most recently used)
        self._cache.move_to_end(key)
        return self._cache[key]

    def put(self, key: int, value: int) -> None:
        if key in self._cache:
            self._cache.move_to_end(key)
        self._cache[key] = value
        if len(self._cache) > self._capacity:
            # Pop the first item (least recently used)
            self._cache.popitem(last=False)
