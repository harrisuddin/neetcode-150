# Valid Parenthesis String

| | |
|---|---|
| **LeetCode ID** | 678 |
| **Difficulty** | Medium |
| **Category** | Greedy |
| **Pattern** | Greedy |
| **LeetCode URL** | https://leetcode.com/problems/valid-parenthesis-string/ |

## Problem

Given a string s containing only '(', ')' and '*', return true if s is valid. '*' can be treated as '(', ')' or an empty string.

## Examples

**Example 1:**
```
Input: s = "()"
Output: true
```

**Example 2:**
```
Input: s = "(*)"
Output: true
```

**Example 3:**
```
Input: s = "(*))"
Output: true
```

## Constraints

- 1 <= s.length <= 100
- s[i] is '(', ')' or '*'.

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(n)

**Space Complexity:** O(1)

**Key Idea:** Track min and max open count. '*' can be open, close, or empty. If max goes negative, invalid. Min clamped to 0.
