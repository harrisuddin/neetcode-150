# Search a 2D Matrix

| | |
|---|---|
| **LeetCode ID** | 74 |
| **Difficulty** | Medium |
| **Category** | Binary Search |
| **Pattern** | Matrix Binary Search |
| **LeetCode URL** | https://leetcode.com/problems/search-a-2d-matrix/ |

## Problem

Write an efficient algorithm that searches for a value target in an m x n integer matrix. The matrix has the properties: integers in each row are sorted from left to right, and the first integer of each row is greater than the last integer of the previous row.

## Examples

**Example 1:**
```
Input: matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]], target = 3
Output: true
```

**Example 2:**
```
Input: matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]], target = 13
Output: false
```

## Constraints

- m == matrix.length
- n == matrix[i].length
- 1 <= m, n <= 100
- -10^4 <= matrix[i][j], target <= 10^4

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(log(m * n))

**Space Complexity:** O(1)

**Key Idea:** Treat the 2D matrix as a 1D sorted array and perform binary search, mapping a 1D index to 2D coordinates using row = mid // n and col = mid % n.
