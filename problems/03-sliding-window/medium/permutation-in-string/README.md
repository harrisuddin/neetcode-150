# Permutation in String

| | |
|---|---|
| **LeetCode ID** | 567 |
| **Difficulty** | Medium |
| **Category** | Sliding Window |
| **Pattern** | Fixed Window |
| **LeetCode URL** | https://leetcode.com/problems/permutation-in-string/ |

## Problem

Given two strings s1 and s2, return true if s2 contains a permutation of s1, or false otherwise. In other words, return true if one of s1's permutations is a substring of s2.

## Examples

**Example 1:**
```
Input: s1 = "ab", s2 = "eidbaooo"
Output: true
Explanation: s2 contains one permutation of s1 ("ba").
```

**Example 2:**
```
Input: s1 = "ab", s2 = "eidboaoo"
Output: false
```

## Constraints

- 1 <= s1.length, s2.length <= 10^4
- s1 and s2 consist of lowercase English letters.

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(n)

**Space Complexity:** O(1)

**Key Idea:** Use a fixed-size sliding window of length s1 over s2. Compare character frequency counts of the window with s1's counts.
