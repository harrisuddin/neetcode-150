# Binary Tree Maximum Path Sum

| | |
|---|---|
| **LeetCode ID** | 124 |
| **Difficulty** | Hard |
| **Category** | Trees |
| **Pattern** | DFS, Path Sum |
| **LeetCode URL** | https://leetcode.com/problems/binary-tree-maximum-path-sum/ |

## Problem

A path in a binary tree is a sequence of nodes where each pair of adjacent nodes in the sequence has an edge connecting them. A node can only appear in the sequence at most once. Given the root of a binary tree, return the maximum path sum of any non-empty path.

## Examples

**Example 1:**
```
Input: root = [1,2,3]
Output: 6
Explanation: The optimal path is 2 -> 1 -> 3 with a path sum of 2 + 1 + 3 = 6.
```

**Example 2:**
```
Input: root = [-10,9,20,null,null,15,7]
Output: 42
Explanation: The optimal path is 15 -> 20 -> 7 with a path sum of 15 + 20 + 7 = 42.
```

## Constraints

- The number of nodes in the tree is in the range [1, 3 * 10^4].
- -1000 <= Node.val <= 1000

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(n)

**Space Complexity:** O(h)

**Key Idea:** At each node, the max path through it is node.val + max(left_gain, right_gain); update global max with node + left + right.
