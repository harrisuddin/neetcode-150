# Maximum Depth of Binary Tree

| | |
|---|---|
| **LeetCode ID** | 104 |
| **Difficulty** | Easy |
| **Category** | Trees |
| **Pattern** | DFS/BFS |
| **LeetCode URL** | https://leetcode.com/problems/maximum-depth-of-binary-tree/ |

## Problem

Given the root of a binary tree, return its maximum depth. The maximum depth is the number of nodes along the longest path from the root node down to the farthest leaf node.

## Examples

**Example 1:**
```
Input: root = [3,9,20,null,null,15,7]
Output: 3
```

**Example 2:**
```
Input: root = [1,null,2]
Output: 2
```

## Constraints

- The number of nodes in the tree is in the range [0, 10^4].
- -100 <= Node.val <= 100

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(n)

**Space Complexity:** O(h)

**Key Idea:** Recursively compute depth as 1 + max(depth of left, depth of right).
