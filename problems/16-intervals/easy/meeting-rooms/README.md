# Meeting Rooms

| | |
|---|---|
| **LeetCode ID** | 252 |
| **Difficulty** | Easy |
| **Category** | Intervals |
| **Pattern** | Sorting |
| **LeetCode URL** | https://leetcode.com/problems/meeting-rooms/ |

## Problem

Given an array of meeting time intervals where intervals[i] = [starti, endi], determine if a person could attend all meetings.

## Examples

**Example 1:**
```
Input: intervals = [[0,30],[5,10],[15,20]]
Output: false
```

**Example 2:**
```
Input: intervals = [[7,10],[2,4]]
Output: true
```

## Constraints

- 0 <= starti < endi <= 10^6
- 0 <= intervals.length <= 10^4

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(n log n)

**Space Complexity:** O(1)

**Key Idea:** Sort intervals by start time. If any adjacent intervals overlap (next start < prev end), return false.
