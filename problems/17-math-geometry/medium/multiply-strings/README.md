# Multiply Strings

| | |
|---|---|
| **LeetCode ID** | 43 |
| **Difficulty** | Medium |
| **Category** | Math & Geometry |
| **Pattern** | String Math |
| **LeetCode URL** | https://leetcode.com/problems/multiply-strings/ |

## Problem

Given two non-negative integers num1 and num2 represented as strings, return the product of num1 and num2, also represented as a string. You must not use any built-in BigInteger library or convert inputs to integer directly.

## Examples

**Example 1:**
```
Input: num1 = "2", num2 = "3"
Output: "6"
```

**Example 2:**
```
Input: num1 = "123", num2 = "456"
Output: "56088"
```

## Constraints

- 1 <= num1.length, num2.length <= 200
- num1 and num2 consist of digits only
- Both num1 and num2 do not contain any leading zero, except the number 0 itself.

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(m * n)

**Space Complexity:** O(m + n)

**Key Idea:** Multiply each digit pair and accumulate into a result array at position i+j. Handle carries at the end.
