# Sum of Two Integers

| | |
|---|---|
| **LeetCode ID** | 371 |
| **Difficulty** | Medium |
| **Category** | Bit Manipulation |
| **Pattern** | Bit Arithmetic |
| **LeetCode URL** | https://leetcode.com/problems/sum-of-two-integers/ |

## Problem

Given two integers a and b, return the sum of the two integers without using the operators + and -.

## Examples

**Example 1:**
```
Input: a = 1, b = 2
Output: 3
```

**Example 2:**
```
Input: a = 2, b = 3
Output: 5
```

## Constraints

- -1000 <= a, b <= 1000

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(1)

**Space Complexity:** O(1)

**Key Idea:** Use XOR for sum without carry, AND with shift for carry. Repeat until carry is 0. Mask to 32 bits for negative handling.
