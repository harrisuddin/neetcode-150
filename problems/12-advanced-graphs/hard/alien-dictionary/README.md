# Alien Dictionary

| | |
|---|---|
| **LeetCode ID** | 269 |
| **Difficulty** | Hard |
| **Category** | Advanced Graphs |
| **Pattern** | Topological Sort |
| **LeetCode URL** | https://leetcode.com/problems/alien-dictionary/ |

## Problem

There is a new alien language that uses the English alphabet. However, the order among the letters is unknown to you. You are given a list of strings words from the alien language's dictionary, where the strings in words are sorted lexicographically by the rules of this new language. Return a string of the unique letters in the new alien language sorted in lexicographically increasing order by the new language's rules. If there is no valid ordering, return an empty string.

## Examples

**Example 1:**
```
Input: words = ["wrt","wrf","er","ett","rftt"]
Output: "wertf"
```

**Example 2:**
```
Input: words = ["z","x"]
Output: "zx"
```

**Example 3:**
```
Input: words = ["z","x","z"]
Output: ""
```

## Constraints

- 1 <= words.length <= 100
- 1 <= words[i].length <= 100
- words[i] consists of only lowercase English letters.

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(C)

**Space Complexity:** O(U + E)

**Key Idea:** Build a directed graph from adjacent word pairs by finding the first differing character, then topologically sort; a cycle or invalid prefix means no ordering.
