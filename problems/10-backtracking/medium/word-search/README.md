# Word Search

| | |
|---|---|
| **LeetCode ID** | 79 |
| **Difficulty** | Medium |
| **Category** | Backtracking |
| **Pattern** | Backtracking, Matrix |
| **LeetCode URL** | https://leetcode.com/problems/word-search/ |

## Problem

Given an m x n grid of characters and a string word, return true if word exists in the grid. The word can be constructed from letters of sequentially adjacent cells, where adjacent cells are horizontally or vertically neighboring. The same letter cell may not be used more than once.

## Examples

**Example 1:**
```
Input: board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], word = "ABCCED"
Output: true
```

**Example 2:**
```
Input: board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], word = "SEE"
Output: true
```

**Example 3:**
```
Input: board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], word = "ABCB"
Output: false
```

## Constraints

- m == board.length
- n == board[i].length
- 1 <= m, n <= 6
- 1 <= word.length <= 15
- board and word consist of only lowercase and uppercase English letters.

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(m * n * 4^L)

**Space Complexity:** O(L)

**Key Idea:** From each matching starting cell, DFS in 4 directions marking visited cells; backtrack by restoring the cell after the recursive calls.
