# Implement Trie (Prefix Tree)

| | |
|---|---|
| **LeetCode ID** | 208 |
| **Difficulty** | Medium |
| **Category** | Tries |
| **Pattern** | Trie Design |
| **LeetCode URL** | https://leetcode.com/problems/implement-trie-prefix-tree/ |

## Problem

A trie (pronounced as "try") or prefix tree is a tree data structure used to efficiently store and retrieve keys in a dataset of strings. Implement the Trie class with insert, search, and startsWith methods.

## Examples

**Example 1:**
```
Input
["Trie", "insert", "search", "search", "startsWith", "insert", "search"]
[[], ["apple"], ["apple"], ["app"], ["app"], ["app"], ["app"]]
Output
[null, null, true, false, true, null, true]

Explanation
Trie trie = new Trie();
trie.insert("apple");
trie.search("apple");   // return True
trie.search("app");     // return False
trie.startsWith("app"); // return True
trie.insert("app");
trie.search("app");     // return True
```

## Constraints

- 1 <= word.length, prefix.length <= 1000
- word and prefix consist only of lowercase English letters.
- At most 3 * 10^4 calls in total will be made to insert, search, and startsWith.

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(m)

**Space Complexity:** O(m * n)

**Key Idea:** Each node stores children in a dict and a flag marking the end of a word.
