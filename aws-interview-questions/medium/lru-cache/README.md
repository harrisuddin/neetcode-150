# LRU Cache

| | |
|---|---|
| **LeetCode ID** | 146 |
| **Difficulty** | Medium |
| **Category** | AWS Interview Questions |
| **Pattern** | Design, Hash Map |
| **AWS Relevance** | Caching layer for S3/CloudFront, ElastiCache eviction policy |

## Problem

Design a data structure that follows the constraints of a Least Recently Used
(LRU) cache.

Implement the `LRUCache` class:
- `LRUCache(int capacity)` initializes the LRU cache with positive capacity.
- `int get(int key)` returns the value of the key if it exists, otherwise -1.
- `void put(int key, int value)` updates the value of the key if it exists.
  Otherwise, add the key-value pair to the cache. If the number of keys
  exceeds the capacity, evict the least recently used key.

The functions `get` and `put` must each run in O(1) average time complexity.

## Examples

**Example 1:**
```
Input:
["LRUCache", "put", "put", "get", "put", "get", "put", "get", "get", "get"]
[[2], [1, 1], [2, 2], [1], [3, 3], [2], [4, 4], [1], [3], [4]]
Output: [null, null, null, 1, null, -1, null, -1, 3, 4]
```

## Constraints

- 1 <= capacity <= 3000
- 0 <= key <= 10^4
- 0 <= value <= 10^5
- At most 2 * 10^5 calls will be made to get and put

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(1) for get and put
**Space Complexity:** O(capacity)
**Key Idea:** Use an OrderedDict to maintain insertion/access order. On get,
move the accessed key to the end (most recently used). On overflow, pop the
first item (least recently used).
