# Merge Intervals

| | |
|---|---|
| **LeetCode ID** | 56 |
| **Difficulty** | Medium |
| **Category** | Intervals |
| **Pattern** | Interval Merge |
| **LeetCode URL** | https://leetcode.com/problems/merge-intervals/ |

## Problem

Given an array of intervals where intervals[i] = [starti, endi], merge all overlapping intervals, and return an array of the non-overlapping intervals that cover all the intervals in the input.

## Examples

**Example 1:**
```
Input: intervals = [[1,3],[2,6],[8,10],[15,18]]
Output: [[1,6],[8,10],[15,18]]
Explanation: Since intervals [1,3] and [2,6] overlap, merge them into [1,6].
```

**Example 2:**
```
Input: intervals = [[1,4],[4,5]]
Output: [[1,4]]
```

## Constraints

- 1 <= intervals.length <= 10^4
- intervals[i].length == 2
- 0 <= starti <= endi <= 10^4

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(n log n)

**Space Complexity:** O(n)

**Key Idea:** Sort by start time, then merge when current interval's start <= last merged interval's end.
