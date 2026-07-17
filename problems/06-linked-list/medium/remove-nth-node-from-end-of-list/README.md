# Remove Nth Node From End of List

| | |
|---|---|
| **LeetCode ID** | 19 |
| **Difficulty** | Medium |
| **Category** | Linked List |
| **Pattern** | Two Pointers |
| **LeetCode URL** | https://leetcode.com/problems/remove-nth-node-from-end-of-list/ |

## Problem

Given the head of a linked list, remove the nth node from the end of the list and return its head. The solution should achieve this in one pass.

## Examples

**Example 1:**
```
Input: head = [1,2,3,4,5], n = 2
Output: [1,2,3,5]
```

**Example 2:**
```
Input: head = [1], n = 1
Output: []
```

**Example 3:**
```
Input: head = [1,2], n = 1
Output: [1]
```

## Constraints

- The number of nodes in the list is sz.
- 1 <= sz <= 30
- 0 <= Node.val <= 100
- 1 <= n <= sz

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(n)

**Space Complexity:** O(1)

**Key Idea:** Use a dummy node and two pointers. Advance the fast pointer n steps first, then move both until fast reaches the end, so slow points to the node before the one to remove.
