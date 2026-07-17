# Climbing Stairs

| | |
|---|---|
| **LeetCode ID** | 70 |
| **Difficulty** | Easy |
| **Category** | 1-D Dynamic Programming |
| **Pattern** | Basic DP |
| **LeetCode URL** | https://leetcode.com/problems/climbing-stairs/ |

## Problem

You are climbing a staircase. It takes n steps to reach the top. Each time you can either climb 1 or 2 steps. In how many distinct ways can you climb to the top?

## Examples

**Example 1:**
```
Input: n = 2
Output: 2
Explanation: There are two ways to climb to the top.
1. 1 step + 1 step
2. 2 steps
```

**Example 2:**
```
Input: n = 3
Output: 3
Explanation: There are three ways to climb to the top.
1. 1 step + 1 step + 1 step
2. 1 step + 2 steps
3. 2 steps + 1 step
```

## Constraints

- 1 <= n <= 45

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(n)

**Space Complexity:** O(1)

**Key Idea:** dp[i] = dp[i-1] + dp[i-2]. This is the Fibonacci sequence. Can optimize to O(1) space with two variables.
