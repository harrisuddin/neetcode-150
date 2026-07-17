# Design Rate Limiter

| | |
|---|---|
| **LeetCode ID** | 359/362 (similar) |
| **Difficulty** | Medium |
| **Category** | AWS Interview Questions |
| **Pattern** | Design, Sliding Window |
| **AWS Relevance** | API Gateway throttling, per-user request quotas |

## Problem

Design a rate limiter that allows at most N requests per user per second.
Each request from a user has a timestamp (in seconds). If a user has already
made N requests in the current second window, the request is rejected.

Implement the `RateLimiter` class:
- `RateLimiter(int rate_limit)` initializes the object with the max requests
  allowed per user per second.
- `bool shouldAllow(int userId)` returns true if the request is allowed,
  otherwise false.

## Examples

**Example 1:**
```
Input:
["RateLimiter", "shouldAllow", "shouldAllow", "shouldAllow", "shouldAllow"]
[[2], [1], [1], [1], [2]]
Output: [null, true, true, false, true]
```

## Constraints

- 1 <= rate_limit <= 10^9
- 1 <= userId <= 10^9
- At most 10^5 calls will be made to shouldAllow

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(1) amortized per call
**Space Complexity:** O(U * N) where U is number of users
**Key Idea:** Maintain a per-user deque of request timestamps. On each call,
evict timestamps older than 1 second, then check if the deque is below the
rate limit before allowing the request.
