# Burst Balloons

| | |
|---|---|
| **LeetCode ID** | 312 |
| **Difficulty** | Hard |
| **Category** | 2-D Dynamic Programming |
| **Pattern** | Interval DP |
| **LeetCode URL** | https://leetcode.com/problems/burst-balloons/ |

## Problem

You are given n balloons, indexed from 0 to n - 1. Each balloon is painted with a number on it represented by an array nums. You are asked to burst all the balloons. If you burst the ith balloon, you will get nums[i - 1] * nums[i] * nums[i + 1] coins. If i - 1 or i + 1 goes out of bounds, treat it as if there is a balloon with a 1 painted on it. Return the maximum coins you can collect by bursting the balloons wisely.

## Examples

**Example 1:**
```
Input: nums = [3,1,5,8]
Output: 167
Explanation: nums = [3,1,5,8] --> [3,5,8] --> [3,8] --> [8] --> []
coins = 3*1*5 + 3*5*8 + 1*3*8 + 1*8*1 = 167
```

**Example 2:**
```
Input: nums = [1,5]
Output: 10
```

## Constraints

- n == nums.length
- 1 <= n <= 300
- 0 <= nums[i] <= 100

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(n^3)

**Space Complexity:** O(n^2)

**Key Idea:** Add sentinel 1s at both ends. dp[left][right] = max coins from bursting balloons between left and right (exclusive). For each k in (left, right), burst k last: dp[left][right] = max(dp[left][k] + dp[k][right] + nums[left]*nums[k]*nums[right]).
