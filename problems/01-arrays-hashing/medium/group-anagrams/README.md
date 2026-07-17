# Group Anagrams

| | |
|---|---|
| **LeetCode ID** | 49 |
| **Difficulty** | Medium |
| **Category** | Arrays & Hashing |
| **Pattern** | Hash Map, Sorting |
| **LeetCode URL** | https://leetcode.com/problems/group-anagrams/ |

## Problem

Given an array of strings strs, group the anagrams together. You can return the answer in any order. An anagram is a word or phrase formed by rearranging the letters of a different word or phrase, using all the original letters exactly once.

## Examples

**Example 1:**
```
Input: strs = ["eat","tea","tan","ate","nat","bat"]
Output: [["bat"],["nat","tan"],["ate","eat","tea"]]
```

**Example 2:**
```
Input: strs = [""]
Output: [[""]]
```

**Example 3:**
```
Input: strs = ["a"]
Output: [["a"]]
```

## Constraints

- 1 <= strs.length <= 10^4
- 0 <= strs[i].length <= 100
- strs[i] consists of lowercase English letters.

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(n * k log k)

**Space Complexity:** O(n * k)

**Key Idea:** Sort each string to use as a hash map key. All anagrams produce the same sorted string, so they group together.
