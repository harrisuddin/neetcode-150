# Longest Substring Without Repeating Characters

| | |
|---|---|
| **LeetCode ID** | 3 |
| **Difficulty** | Medium |
| **Category** | Sliding Window |
| **Pattern** | Variable Window |
| **LeetCode URL** | https://leetcode.com/problems/longest-substring-without-repeating-characters/ |

## Problem

Given a string s, find the length of the longest substring without repeating characters. A substring is a contiguous non-empty sequence of characters within a string.

## Examples

**Example 1:**
```
Input: s = "abcabcbb"
Output: 3
Explanation: The answer is "abc", with the length of 3.
```

**Example 2:**
```
Input: s = "bbbbb"
Output: 1
Explanation: The answer is "b", with the length of 1.
```

**Example 3:**
```
Input: s = "pwwkew"
Output: 3
Explanation: The answer is "wke", with the length of 3.
```

## Constraints

- 0 <= s.length <= 5 * 10^4
- s consists of English letters, digits, symbols, and spaces.

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(n)

**Space Complexity:** O(min(n, m))

**Key Idea:** Use a sliding window with a set to track characters. Expand the right pointer, and shrink from the left when a duplicate is found.
