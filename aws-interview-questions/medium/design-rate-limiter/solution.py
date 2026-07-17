"""
Design Rate Limiter (LeetCode similar to 359/362)

Design a rate limiter that allows at most N requests per user per second.
Each request from a user has a timestamp (in seconds). If a user has already
made N requests in the current second window, the request is rejected.

Implement the RateLimiter class:
- RateLimiter(int rate_limit) initializes the object with the max requests
  allowed per user per second.
- bool shouldAllow(int userId) returns true if the request is allowed,
  otherwise false.

Note: This implementation uses the current wall-clock time for each call.

Time Complexity: O(1) amortized per shouldAllow call
Space Complexity: O(U * N) where U is number of users and N is rate_limit
"""

import time
from collections import deque


class RateLimiter:
    def __init__(self, rate_limit: int):
        self._rate_limit = rate_limit
        self._user_requests = {}  # userId -> deque of timestamps

    def shouldAllow(self, userId: int) -> bool:
        now = int(time.time())
        if userId not in self._user_requests:
            self._user_requests[userId] = deque()

        timestamps = self._user_requests[userId]
        # Evict timestamps older than 1 second
        while timestamps and timestamps[0] <= now - 1:
            timestamps.popleft()

        if len(timestamps) < self._rate_limit:
            timestamps.append(now)
            return True
        return False
