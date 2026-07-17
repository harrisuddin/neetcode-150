# Spiral Matrix

| | |
|---|---|
| **LeetCode ID** | 54 |
| **Difficulty** | Medium |
| **Category** | Math & Geometry |
| **Pattern** | Matrix Traversal |
| **LeetCode URL** | https://leetcode.com/problems/spiral-matrix/ |

## Problem

Given an m x n matrix, return all elements of the matrix in spiral order.

## Examples

**Example 1:**
```
Input: matrix = [[1,2,3],[4,5,6],[7,8,9]]
Output: [1,2,3,6,9,8,7,4,5]
```

**Example 2:**
```
Input: matrix = [[1,2,3,4],[5,6,7,8],[9,10,11,12]]
Output: [1,2,3,4,8,12,11,10,9,5,6,7]
```

## Constraints

- m == matrix.length
- n == matrix[i].length
- 1 <= m, n <= 10
- -100 <= matrix[i][j] <= 100

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(m * n)

**Space Complexity:** O(1)

**Key Idea:** Maintain four boundaries (top, bottom, left, right). Traverse in spiral, shrinking boundaries after each direction.
