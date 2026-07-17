# Non-overlapping Intervals

| | |
|---|---|
| **LeetCode ID** | 435 |
| **Difficulty** | Medium |
| **Category** | Intervals |
| **Pattern** | Greedy |
| **LeetCode URL** | https://leetcode.com/problems/non-overlapping-intervals/ |

## Problem

Given an array of intervals, return the minimum number of intervals you need to remove to make the rest of the intervals non-overlapping.

## Examples

**Example 1:**
```
Input: intervals = [[1,2],[2,3],[3,4],[1,3]]
Output: 1
Explanation: [1,3] can be removed and the rest of the intervals are non-overlapping.
```

**Example 2:**
```
Input: intervals = [[1,2],[1,2],[1,2]]
Output: 2
Explanation: You need to remove two [1,2] to make the rest of the intervals non-overlapping.
```

**Example 3:**
```
Input: intervals = [[1,2],[2,3]]
Output: 0
```

## Constraints

- 1 <= intervals.length <= 10^5
- intervals[i].length == 2
- -5 * 10^4 <= starti < endi <= 5 * 10^4

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(n log n)

**Space Complexity:** O(1)

**Key Idea:** Sort by end time. Greedily keep intervals that end earliest; count removals when overlap occurs.
