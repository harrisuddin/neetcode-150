# Trapping Rain Water

| | |
|---|---|
| **LeetCode ID** | 42 |
| **Difficulty** | Hard |
| **Category** | Two Pointers |
| **Pattern** | Two Pointers |
| **LeetCode URL** | https://leetcode.com/problems/trapping-rain-water/ |

## Problem

Given n non-negative integers representing an elevation map where the width of each bar is 1, compute how much water it can trap after raining.

## Examples

**Example 1:**
```
Input: height = [0,1,0,2,1,0,1,3,2,1,2,1]
Output: 6
```

**Example 2:**
```
Input: height = [4,2,0,3,2,5]
Output: 9
```

## Constraints

- n == height.length
- 1 <= n <= 2 * 10^4
- 0 <= height[i] <= 10^5

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(n)

**Space Complexity:** O(1)

**Key Idea:** Use two pointers tracking left_max and right_max. Move the pointer on the side with the smaller max, adding the trapped water at each step.
