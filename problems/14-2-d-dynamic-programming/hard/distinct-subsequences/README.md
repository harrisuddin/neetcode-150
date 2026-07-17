# Distinct Subsequences

| | |
|---|---|
| **LeetCode ID** | 115 |
| **Difficulty** | Hard |
| **Category** | 2-D Dynamic Programming |
| **Pattern** | String DP |
| **LeetCode URL** | https://leetcode.com/problems/distinct-subsequences/ |

## Problem

Given two strings s and t, return the number of distinct subsequences of s which equals t. The test cases are generated so that the answer fits in a 32-bit signed integer.

## Examples

**Example 1:**
```
Input: s = "rabbbit", t = "rabbit"
Output: 3
Explanation: There are 3 ways you can generate "rabbit" from s: ra[b]bbit, rab[b]bit, and rabb[b]it.
```

**Example 2:**
```
Input: s = "babgbag", t = "bag"
Output: 5
Explanation: There are 5 ways to generate "bag" from s.
```

## Constraints

- 1 <= s.length, t.length <= 1000
- s and t consist of English letters.

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(m * n)

**Space Complexity:** O(m * n)

**Key Idea:** dp[i][j] = number of ways to match t[0:j] using s[0:i]. If s[i-1]==t[j-1], dp[i][j] = dp[i-1][j-1] + dp[i-1][j]. Otherwise, dp[i][j] = dp[i-1][j].
