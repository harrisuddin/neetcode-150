# Time Based Key-Value Store

| | |
|---|---|
| **LeetCode ID** | 981 |
| **Difficulty** | Medium |
| **Category** | AWS Interview Questions |
| **Pattern** | Binary Search, Design |
| **AWS Relevance** | DynamoDB TTL, versioned data retrieval, point-in-time lookups |

## Problem

Design a time-based key-value data structure that can store multiple values
for the same key at different time stamps and retrieve the value at a certain
timestamp.

Implement the `TimeMap` class:
- `TimeMap()` initializes the object.
- `void set(string key, string value, int timestamp)` stores the key with the
  value at the given time timestamp.
- `string get(string key, int timestamp)` returns the most recent value of key
  with `timestamp_prev <= timestamp`. If there are no values, return `""`.

Note that all set operations are called in strictly increasing order of
timestamp.

## Examples

**Example 1:**
```
Input:
["TimeMap","set","get","get","set","get","get"]
[[],["foo","bar",1],["foo",1],["foo",3],["foo","bar2",4],["foo",4],["foo",5]]
Output: [null,null,"bar","bar",null,"bar2","bar2"]
```

## Constraints

- 1 <= key.length, value.length <= 100
- key and value consist of lowercase English letters and digits
- 1 <= timestamp <= 10^7
- All the timestamps of set are strictly increasing
- At most 2 * 10^5 calls will be made to set and get

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(log N) for get, O(1) for set
**Space Complexity:** O(N)
**Key Idea:** Store each key's values in a list of `(timestamp, value)` tuples
kept in sorted order (guaranteed by monotonic timestamps). On get, binary
search for the rightmost entry with timestamp <= target.
