"""
Design Hit Counter (LeetCode 362)

Design a hit counter which counts the number of hits received in the past
5 minutes (i.e., the past 300 seconds).

Each hit consists of a timestamp (in seconds granularity) and you may assume
that calls are being made to the system in chronological order (i.e.,
timestamp is monotonically increasing). Several hits may arrive at the same
timestamp.

Time Complexity: O(n) for hit (amortized), O(n) for getHits
Space Complexity: O(n)
"""

from collections import deque


class HitCounter:
    def __init__(self):
        self.hits = deque()

    def hit(self, timestamp: int) -> None:
        self.hits.append(timestamp)

    def getHits(self, timestamp: int) -> int:
        # Remove hits older than 300 seconds
        while self.hits and self.hits[0] <= timestamp - 300:
            self.hits.popleft()
        return len(self.hits)
