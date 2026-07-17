# Palindromic Substrings

| | |
|---|---|
| **LeetCode ID** | 647 |
| **Difficulty** | Medium |
| **Category** | 1-D Dynamic Programming |
| **Pattern** | String DP |
| **LeetCode URL** | https://leetcode.com/problems/palindromic-substrings/ |

## Problem

Given a string s, return the number of palindromic substrings in it. A string is a palindrome when it reads the same backward as forward. A substring is a contiguous sequence of characters within the string.

## Examples

**Example 1:**
```
Input: s = "abc"
Output: 3
Explanation: Three palindromic strings: "a", "b", "c".
```

**Example 2:**
```
Input: s = "aaa"
Output: 6
Explanation: Six palindromic strings: "a", "a", "a", "aa", "aa", "aaa".
```

## Constraints

- 1 <= s.length <= 1000
- s consists of lowercase English letters.

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(n^2)

**Space Complexity:** O(1)

**Key Idea:** Expand around each of the 2n-1 centers and count every palindrome found during expansion.
