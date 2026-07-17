# Regular Expression Matching

| | |
|---|---|
| **LeetCode ID** | 10 |
| **Difficulty** | Hard |
| **Category** | 2-D Dynamic Programming |
| **Pattern** | String DP |
| **LeetCode URL** | https://leetcode.com/problems/regular-expression-matching/ |

## Problem

Given an input string s and a pattern p, implement regular expression matching with support for '.' and '*' where '.' matches any single character and '*' matches zero or more of the preceding element. The matching should cover the entire input string (not partial).

## Examples

**Example 1:**
```
Input: s = "aa", p = "a"
Output: false
Explanation: "a" does not match the entire string "aa".
```

**Example 2:**
```
Input: s = "aa", p = "a*"
Output: true
Explanation: '*' means zero or more of the preceding element, 'a'. Therefore, by repeating 'a' once, it becomes "aa".
```

**Example 3:**
```
Input: s = "ab", p = ".*"
Output: true
Explanation: ".*" means "zero or more of any character".
```

## Constraints

- 1 <= s.length <= 20, 1 <= p.length <= 20
- s contains only lowercase letters.
- p contains only lowercase letters, '.', and '*'.
- It is guaranteed for each appearance of the character '*', there will be a previous valid character to match.

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(m * n)

**Space Complexity:** O(m * n)

**Key Idea:** dp[i][j] = whether s[0:i] matches p[0:j]. If p[j-1]=='*', dp[i][j] = dp[i][j-2] (zero occurrences) or (dp[i-1][j] and match(s[i-1], p[j-2])) (one or more). Otherwise, dp[i][j] = dp[i-1][j-1] and match(s[i-1], p[j-1]).
