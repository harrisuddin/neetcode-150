# Valid Anagram

| | |
|---|---|
| **LeetCode ID** | 242 |
| **Difficulty** | Easy |
| **Category** | Arrays & Hashing |
| **Pattern** | Character Count |
| **LeetCode URL** | https://leetcode.com/problems/valid-anagram/ |

## Problem

Given two strings s and t, return true if t is an anagram of s, and false otherwise. An anagram is a word or phrase formed by rearranging the letters of a different word or phrase, typically using all the original letters exactly once.

## Examples

**Example 1:**
```
Input: s = "anagram", t = "nagaram"
Output: true
```

**Example 2:**
```
Input: s = "rat", t = "car"
Output: false
```

## Constraints

- 1 <= s.length, t.length <= 5 * 10^4
- s and t consist of lowercase English letters.

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(n)

**Space Complexity:** O(1)

**Key Idea:** Count character frequencies for both strings and compare. Since there are only 26 lowercase letters, space is O(1).
