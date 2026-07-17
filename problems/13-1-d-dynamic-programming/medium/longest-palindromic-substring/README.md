# Longest Palindromic Substring

| | |
|---|---|
| **LeetCode ID** | 5 |
| **Difficulty** | Medium |
| **Category** | 1-D Dynamic Programming |
| **Pattern** | String DP |
| **LeetCode URL** | https://leetcode.com/problems/longest-palindromic-substring/ |

## Problem

Given a string s, return the longest palindromic substring in s. A palindrome is a string that reads the same forward and backward.

## Examples

**Example 1:**
```
Input: s = "babad"
Output: "bab"
Explanation: "aba" is also a valid answer.
```

**Example 2:**
```
Input: s = "cbbd"
Output: "bb"
```

## Constraints

- 1 <= s.length <= 1000
- s consist of only digits and English letters.

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(n^2)

**Space Complexity:** O(1)

**Key Idea:** Expand around each center (both single char and between two chars). There are 2n-1 centers. Track the longest palindrome found.
