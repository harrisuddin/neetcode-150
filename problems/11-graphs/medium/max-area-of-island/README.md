# Max Area of Island

| | |
|---|---|
| **LeetCode ID** | 695 |
| **Difficulty** | Medium |
| **Category** | Graphs |
| **Pattern** | DFS |
| **LeetCode URL** | https://leetcode.com/problems/max-area-of-island/ |

## Problem

You are given an m x n binary matrix grid. An island is a group of 1's (representing land) connected 4-directionally (horizontal or vertical). The area of an island is the number of cells with a value 1 in the island. Return the maximum area of an island in grid. If there is no island, return 0.

## Examples

**Example 1:**
```
Input: grid = [[0,0,1,0,0,0,0,1,0,0,0,0,0],[0,0,0,0,0,0,0,1,1,1,0,0,0],[0,1,1,0,1,0,0,0,0,0,0,0,0],[0,1,0,0,1,1,0,0,1,0,1,0,0],[0,1,0,0,1,1,0,0,1,1,1,0,0],[0,0,0,0,0,0,0,0,0,0,1,0,0],[0,0,0,0,0,0,0,1,1,1,0,0,0],[0,0,0,0,0,0,0,1,1,0,0,0,0]]
Output: 6
```

**Example 2:**
```
Input: grid = [[0,0,0,0,0,0,0,0]]
Output: 0
```

## Constraints

- m == grid.length
- n == grid[i].length
- 1 <= m, n <= 50
- grid[i][j] is either 0 or 1.

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(m * n)

**Space Complexity:** O(m * n)

**Key Idea:** DFS from each unvisited land cell, counting the area and marking visited cells, tracking the global maximum.
