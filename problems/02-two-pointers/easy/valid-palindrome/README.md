# Valid Palindrome

| | |
|---|---|
| **LeetCode ID** | 125 |
| **Difficulty** | Easy |
| **Category** | Two Pointers |
| **Pattern** | Two Pointers |
| **LeetCode URL** | https://leetcode.com/problems/valid-palindrome/ |

## Problem

A phrase is a palindrome if, after converting all uppercase letters into lowercase letters and removing all non-alphanumeric characters, it reads the same forward and backward. Alphanumeric characters include letters and numbers. Given a string s, return true if it is a palindrome, or false otherwise.

## Examples

**Example 1:**
```
Input: s = "A man, a plan, a canal: Panama"
Output: true
Explanation: "amanaplanacanalpanama" is a palindrome.
```

**Example 2:**
```
Input: s = "race a car"
Output: false
Explanation: "raceacar" is not a palindrome.
```

**Example 3:**
```
Input: s = " "
Output: true
Explanation: s is an empty string "" after removing non-alphanumeric characters.
```

## Constraints

- 1 <= s.length <= 2 * 10^5
- s consists only of printable ASCII characters.

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(n)

**Space Complexity:** O(1)

**Key Idea:** Use two pointers from both ends, skipping non-alphanumeric characters and comparing the lowercased characters.
