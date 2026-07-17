# Design Hit Counter

| | |
|---|---|
| **LeetCode ID** | 362 |
| **Difficulty** | Easy |
| **Category** | AWS Interview Questions |
| **Pattern** | Design, Queue |
| **AWS Relevance** | Request counting per time window (API Gateway, CloudWatch) |

## Problem

Design a hit counter which counts the number of hits received in the past 5
minutes (i.e., the past 300 seconds).

Each hit consists of a timestamp (in seconds granularity) and you may assume
that calls are being made to the system in chronological order (i.e.,
timestamp is monotonically increasing). Several hits may arrive at the same
timestamp.

Implement the `HitCounter` class:
- `HitCounter()` initializes the object
- `void hit(int timestamp)` records a hit at the given timestamp
- `int getHits(int timestamp)` returns the number of hits in the past 5 minutes

## Examples

**Example 1:**
```
Input:
["HitCounter", "hit", "hit", "hit", "getHits", "hit", "getHits", "getHits"]
[[], [1], [2], [3], [4], [300], [300], [301]]
Output: [null, null, null, null, 3, null, 4, 3]
```

## Constraints

- All calls are made in chronological order
- 1 <= timestamp <= 2 * 10^9

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(1) amortized for hit, O(n) for getHits (where n is expired hits)

**Space Complexity:** O(n)

**Key Idea:** Use a deque to store hit timestamps. On getHits, popleft all
timestamps older than 300 seconds, then return the deque length.
