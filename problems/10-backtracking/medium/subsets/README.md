# Subsets

| | |
|---|---|
| **LeetCode ID** | 78 |
| **Difficulty** | Medium |
| **Category** | Backtracking |
| **Pattern** | Backtracking |
| **LeetCode URL** | https://leetcode.com/problems/subsets/ |

## Problem

Given an integer array nums of unique elements, return all possible subsets (the power set). The solution set must not contain duplicate subsets. Return the answer in any order.

## Examples

**Example 1:**
```
Input: nums = [1,2,3]
Output: [[],[1],[2],[1,2],[3],[1,3],[2,3],[1,2,3]]
```

**Example 2:**
```
Input: nums = [0]
Output: [[],[0]]
```

## Constraints

- 1 <= nums.length <= 10
- -10 <= nums[i] <= 10
- All the numbers of nums are unique.

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(n * 2^n)

**Space Complexity:** O(n)

**Key Idea:** Recursively decide for each element whether to include it or not, building subsets via backtracking.
