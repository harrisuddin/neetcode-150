# Combination Sum II

| | |
|---|---|
| **LeetCode ID** | 40 |
| **Difficulty** | Medium |
| **Category** | Backtracking |
| **Pattern** | Backtracking, Duplicates |
| **LeetCode URL** | https://leetcode.com/problems/combination-sum-ii/ |

## Problem

Given a collection of candidate numbers (candidates) and a target number (target), find all unique combinations in candidates where the candidate numbers sum to target. Each number in candidates may only be used once in the combination. The solution set must not contain duplicate combinations.

## Examples

**Example 1:**
```
Input: candidates = [10,1,2,7,6,1,5], target = 8
Output: [[1,1,6],[1,2,5],[1,7],[2,6]]
```

**Example 2:**
```
Input: candidates = [2,5,2,1,2], target = 5
Output: [[1,2,2],[5]]
```

## Constraints

- 1 <= candidates.length <= 100
- 1 <= candidates[i] <= 50
- 1 <= target <= 30

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(2^n)

**Space Complexity:** O(n)

**Key Idea:** Sort candidates, then skip duplicates at the same recursion depth and advance the index each step so each element is used at most once.
