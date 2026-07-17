# Subsets II

| | |
|---|---|
| **LeetCode ID** | 90 |
| **Difficulty** | Medium |
| **Category** | Backtracking |
| **Pattern** | Backtracking, Duplicates |
| **LeetCode URL** | https://leetcode.com/problems/subsets-ii/ |

## Problem

Given an integer array nums that may contain duplicates, return all possible subsets (the power set). The solution set must not contain duplicate subsets. Return the answer in any order.

## Examples

**Example 1:**
```
Input: nums = [1,2,2]
Output: [[],[1],[1,2],[1,2,2],[2],[2,2]]
```

**Example 2:**
```
Input: nums = [0]
Output: [[],[0]]
```

## Constraints

- 1 <= nums.length <= 10
- -10 <= nums[i] <= 10

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(n * 2^n)

**Space Complexity:** O(n)

**Key Idea:** Sort the array first, then skip duplicate elements at the same recursion depth to avoid generating duplicate subsets.
