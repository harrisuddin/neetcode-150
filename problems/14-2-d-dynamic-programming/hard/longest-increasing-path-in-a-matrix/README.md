# Longest Increasing Path in a Matrix

| | |
|---|---|
| **LeetCode ID** | 329 |
| **Difficulty** | Hard |
| **Category** | 2-D Dynamic Programming |
| **Pattern** | DFS + Memoization |
| **LeetCode URL** | https://leetcode.com/problems/longest-increasing-path-in-a-matrix/ |

## Problem

Given an m x n integers matrix, return the length of the longest increasing path in the matrix. From each cell, you can either move in four directions: left, right, up, or down. You may not move diagonally or move outside the boundary (i.e., wrap-around is not allowed).

## Examples

**Example 1:**
```
Input: matrix = [[9,9,4],[6,6,8],[2,1,1]]
Output: 4
Explanation: The longest increasing path is [1, 2, 6, 9].
```

**Example 2:**
```
Input: matrix = [[3,4,5],[3,2,6],[2,2,1]]
Output: 4
Explanation: The longest increasing path is [3, 4, 5, 6].
```

**Example 3:**
```
Input: matrix = [[1]]
Output: 1
```

## Constraints

- m == matrix.length
- n == matrix[i].length
- 1 <= m, n <= 200
- 0 <= matrix[i][j] <= 2^31 - 1

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(m * n)

**Space Complexity:** O(m * n)

**Key Idea:** Use DFS with memoization. From each cell, explore neighbors with strictly greater values. Memo[i][j] stores the longest increasing path starting from (i, j).
