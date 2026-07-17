# Generate Parentheses

| | |
|---|---|
| **LeetCode ID** | 22 |
| **Difficulty** | Medium |
| **Category** | Stack |
| **Pattern** | Backtracking, Stack |
| **LeetCode URL** | https://leetcode.com/problems/generate-parentheses/ |

## Problem

Given n pairs of parentheses, write a function to generate all combinations of well-formed parentheses. A combination is well-formed if every open bracket has a matching close bracket in the correct order.

## Examples

**Example 1:**
```
Input: n = 3
Output: ["((()))","(()())","(())()","()(())","()()()"]
```

**Example 2:**
```
Input: n = 1
Output: ["()"]
```

## Constraints

- 1 <= n <= 8

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(4^n / sqrt(n))

**Space Complexity:** O(n)

**Key Idea:** Use backtracking, adding open parentheses while open < n and close parentheses while close < open, to build all valid combinations.
