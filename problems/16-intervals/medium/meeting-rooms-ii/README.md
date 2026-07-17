# Meeting Rooms II

| | |
|---|---|
| **LeetCode ID** | 253 |
| **Difficulty** | Medium |
| **Category** | Intervals |
| **Pattern** | Heap, Greedy |
| **LeetCode URL** | https://leetcode.com/problems/meeting-rooms-ii/ |

## Problem

Given an array of meeting time intervals, find the minimum number of conference rooms required.

## Examples

**Example 1:**
```
Input: intervals = [[0,30],[5,10],[15,20]]
Output: 2
```

**Example 2:**
```
Input: intervals = [[7,10],[2,4]]
Output: 1
```

## Constraints

- 1 <= intervals.length <= 10^4
- 0 <= starti < endi <= 10^6

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(n log n)

**Space Complexity:** O(n)

**Key Idea:** Sort by start time. Use a min-heap of end times. If the earliest ending meeting is done, reuse the room.
