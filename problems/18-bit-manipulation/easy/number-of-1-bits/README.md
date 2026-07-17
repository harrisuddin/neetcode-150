# Number of 1 Bits

| | |
|---|---|
| **LeetCode ID** | 191 |
| **Difficulty** | Easy |
| **Category** | Bit Manipulation |
| **Pattern** | Bit Counting |
| **LeetCode URL** | https://leetcode.com/problems/number-of-1-bits/ |

## Problem

Write a function that takes the binary representation of an unsigned integer and returns the number of '1' bits it has (also known as the Hamming weight).

## Examples

**Example 1:**
```
Input: n = 00000000000000000000000000001011
Output: 3
```

**Example 2:**
```
Input: n = 00000000000000000000000010000000
Output: 1
```

**Example 3:**
```
Input: n = 11111111111111111111111111111101
Output: 31
```

## Constraints

- The input must be a binary string of length 32.

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(1)

**Space Complexity:** O(1)

**Key Idea:** Use n & (n-1) to remove the lowest set bit repeatedly, counting iterations until n is 0.
