# Palindrome Partitioning

| | |
|---|---|
| **LeetCode ID** | 131 |
| **Difficulty** | Medium |
| **Category** | Backtracking |
| **Pattern** | Backtracking, String |
| **LeetCode URL** | https://leetcode.com/problems/palindrome-partitioning/ |

## Problem

Given a string s, partition s such that every substring of the partition is a palindrome. Return all possible palindrome partitioning of s.

## Examples

**Example 1:**
```
Input: s = "aab"
Output: [["a","a","b"],["aa","b"]]
```

**Example 2:**
```
Input: s = "a"
Output: [["a"]]
```

## Constraints

- 1 <= s.length <= 16
- s contains only lowercase English letters.

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(n * 2^n)

**Space Complexity:** O(n)

**Key Idea:** Backtrack by trying every prefix; only recurse when the prefix is a palindrome, building up partitions of the remaining suffix.
