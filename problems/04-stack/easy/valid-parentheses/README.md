# Valid Parentheses

| | |
|---|---|
| **LeetCode ID** | 20 |
| **Difficulty** | Easy |
| **Category** | Stack |
| **Pattern** | Stack Matching |
| **LeetCode URL** | https://leetcode.com/problems/valid-parentheses/ |

## Problem

Given a string s containing just the characters '(', ')', '{', '}', '[' and ']', determine if the input string is valid. An input string is valid if open brackets must be closed by the same type of brackets, open brackets must be closed in the correct order, and every close bracket has a corresponding open bracket of the same type.

## Examples

**Example 1:**
```
Input: s = "()"
Output: true
```

**Example 2:**
```
Input: s = "()[]{}"
Output: true
```

**Example 3:**
```
Input: s = "(]"
Output: false
```

## Constraints

- 1 <= s.length <= 10^4
- s consists of parentheses only '()[]{}'.

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(n)

**Space Complexity:** O(n)

**Key Idea:** Use a stack to track open brackets. When a close bracket is encountered, verify it matches the top of the stack.
