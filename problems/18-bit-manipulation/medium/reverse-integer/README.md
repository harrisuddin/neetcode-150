# Reverse Integer

| | |
|---|---|
| **LeetCode ID** | 7 |
| **Difficulty** | Medium |
| **Category** | Bit Manipulation |
| **Pattern** | Integer Manipulation |
| **LeetCode URL** | https://leetcode.com/problems/reverse-integer/ |

## Problem

Given a signed 32-bit integer x, return x with its digits reversed. If reversing x causes the value to go outside the signed 32-bit integer range [-2^31, 2^31 - 1], then return 0.

## Examples

**Example 1:**
```
Input: x = 123
Output: 321
```

**Example 2:**
```
Input: x = -123
Output: -321
```

**Example 3:**
```
Input: x = 120
Output: 21
```

## Constraints

- -2^31 <= x <= 2^31 - 1

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(log x)

**Space Complexity:** O(1)

**Key Idea:** Pop digits from x using modulo and push onto reversed result. Check for 32-bit overflow before each push.
