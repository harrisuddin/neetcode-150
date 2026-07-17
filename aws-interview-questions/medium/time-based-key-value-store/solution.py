"""
Time Based Key-Value Store (LeetCode 981)

Design a time-based key-value data structure that can store multiple values
for the same key at different time stamps and retrieve the value at a certain
timestamp.

Implement the TimeMap class:
- TimeMap() initializes the object.
- void set(string key, string value, int timestamp) stores the key with the
  value at the given time timestamp.
- string get(string key, int timestamp) returns the most recent value of key
  with timestamp_prev <= timestamp. If there are no values, return "".

Note that all set operations are called in strictly increasing order of
timestamp.

Time Complexity: O(log N) for get, O(1) for set
Space Complexity: O(N) where N is the number of set operations
"""

from typing import List, Tuple
import bisect


class TimeMap:
    def __init__(self):
        self._store = {}  # key -> list of (timestamp, value)

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self._store:
            self._store[key] = []
        self._store[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self._store:
            return ""
        entries = self._store[key]
        # Binary search for the rightmost timestamp <= target
        idx = bisect.bisect_right(entries, timestamp, key=lambda x: x[0]) - 1
        if idx < 0:
            return ""
        return entries[idx][1]
