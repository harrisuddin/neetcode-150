# Construct Binary Tree from Preorder and Inorder Traversal

| | |
|---|---|
| **LeetCode ID** | 105 |
| **Difficulty** | Medium |
| **Category** | Trees |
| **Pattern** | Tree Construction |
| **LeetCode URL** | https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/ |

## Problem

Given two integer arrays preorder and inorder where preorder is the preorder traversal of a binary tree and inorder is the inorder traversal of the same tree, construct and return the binary tree.

## Examples

**Example 1:**
```
Input: preorder = [3,9,20,15,7], inorder = [9,3,15,20,7]
Output: [3,9,20,null,null,15,7]
```

**Example 2:**
```
Input: preorder = [-1], inorder = [-1]
Output: [-1]
```

## Constraints

- 1 <= preorder.length <= 3000
- inorder.length == preorder.length
- -3000 <= preorder[i], inorder[i] <= 3000
- preorder and inorder consist of unique values.
- Each value of inorder also appears in preorder.
- preorder is guaranteed to be the preorder traversal of the tree.
- inorder is guaranteed to be the inorder traversal of the tree.

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(n)

**Space Complexity:** O(n)

**Key Idea:** First element of preorder is the root; find it in inorder to split left and right subtrees.
