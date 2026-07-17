# Reverse Bits

| | |
|---|---|
| **LeetCode ID** | 190 |
| **Difficulty** | Easy |
| **Category** | Bit Manipulation |
| **Pattern** | Bit Reversal |
| **LeetCode URL** | https://leetcode.com/problems/reverse-bits/ |

## Problem

Reverse bits of a given 32 bits unsigned integer. The input is a binary representation of an unsigned integer.

## Examples

**Example 1:**
```
Input: n = 00000010100101000001111010011100
Output: 964176192 (00111001011110000010100101000000)
```

**Example 2:**
```
Input: n = 11111111111111111111111111111101
Output: 3221225471 (10111111111111111111111111111111)
```

## Constraints

- The input must be a binary string of length 32.

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(1)

**Space Complexity:** O(1)

**Key Idea:** Build result by shifting result left and adding the LSB of n, then shifting n right, 32 times.
