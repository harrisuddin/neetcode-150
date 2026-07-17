# Largest Rectangle in Histogram

| | |
|---|---|
| **LeetCode ID** | 84 |
| **Difficulty** | Hard |
| **Category** | Stack |
| **Pattern** | Monotonic Stack |
| **LeetCode URL** | https://leetcode.com/problems/largest-rectangle-in-histogram/ |

## Problem

Given an array of integers heights representing the histogram's bar height where the width of each bar is 1, return the area of the largest rectangle in the histogram. The rectangle must be formed by contiguous bars.

## Examples

**Example 1:**
```
Input: heights = [2,1,5,6,2,3]
Output: 10
```

**Example 2:**
```
Input: heights = [2,4]
Output: 4
```

## Constraints

- 1 <= heights.length <= 10^5
- 0 <= heights[i] <= 10^4

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(n)

**Space Complexity:** O(n)

**Key Idea:** Use a monotonic increasing stack of indices. When a bar is shorter than the stack top, pop and compute the area with the popped height as the smallest bar.
