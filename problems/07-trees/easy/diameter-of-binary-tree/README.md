# Diameter of Binary Tree

| | |
|---|---|
| **LeetCode ID** | 543 |
| **Difficulty** | Easy |
| **Category** | Trees |
| **Pattern** | DFS |
| **LeetCode URL** | https://leetcode.com/problems/diameter-of-binary-tree/ |

## Problem

Given the root of a binary tree, return the length of the diameter of the tree. The diameter of a binary tree is the length of the longest path between any two nodes in a tree. This path may or may not pass through the root.

## Examples

**Example 1:**
```
Input: root = [1,2,3,4,5]
Output: 3
Explanation: 3 is the length of the path [4,2,1,3] or [5,2,1,3].
```

**Example 2:**
```
Input: root = [1,2]
Output: 1
```

## Constraints

- The number of nodes in the tree is in the range [1, 10^4].
- -100 <= Node.val <= 100

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(n)

**Space Complexity:** O(h)

**Key Idea:** Track the longest path (diameter) as the sum of left and right depths at each node.
