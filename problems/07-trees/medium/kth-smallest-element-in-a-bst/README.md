# Kth Smallest Element in a BST

| | |
|---|---|
| **LeetCode ID** | 230 |
| **Difficulty** | Medium |
| **Category** | Trees |
| **Pattern** | Inorder Traversal |
| **LeetCode URL** | https://leetcode.com/problems/kth-smallest-element-in-a-bst/ |

## Problem

Given the root of a binary search tree, and an integer k, return the kth smallest value (1-indexed) among all the values of the nodes in the tree.

## Examples

**Example 1:**
```
Input: root = [3,1,4,null,2], k = 1
Output: 1
```

**Example 2:**
```
Input: root = [5,3,6,2,4,null,null,1], k = 3
Output: 3
```

## Constraints

- The number of nodes in the tree is in the range [1, 10^4].
- 0 <= Node.val <= 10^4
- 1 <= k <= n

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(n)

**Space Complexity:** O(h)

**Key Idea:** Inorder traversal of a BST yields sorted values; stop at the kth element.
