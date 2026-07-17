# Counting Bits

| | |
|---|---|
| **LeetCode ID** | 338 |
| **Difficulty** | Easy |
| **Category** | Bit Manipulation |
| **Pattern** | DP + Bits |
| **LeetCode URL** | https://leetcode.com/problems/counting-bits/ |

## Problem

Given an integer n, return an array ans of length n + 1 such that for each i (0 <= i <= n), ans[i] is the number of 1's in the binary representation of i.

## Examples

**Example 1:**
```
Input: n = 2
Output: [0,1,1]
```

**Example 2:**
```
Input: n = 5
Output: [0,1,1,2,1,2]
```

## Constraints

- 0 <= n <= 10^5

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(n)

**Space Complexity:** O(n)

**Key Idea:** ans[i] = ans[i >> 1] + (i & 1). The bit count of i equals the count of i//2 plus the least significant bit.
