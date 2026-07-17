# Reverse Linked List

| | |
|---|---|
| **LeetCode ID** | 206 |
| **Difficulty** | Easy |
| **Category** | Linked List |
| **Pattern** | Iterative/Recursive |
| **LeetCode URL** | https://leetcode.com/problems/reverse-linked-list/ |

## Problem

Given the head of a singly linked list, reverse the list, and return the reversed list. The nodes' next pointers should be rearranged so that the last node becomes the first and vice versa.

## Examples

**Example 1:**
```
Input: head = [1,2,3,4,5]
Output: [5,4,3,2,1]
```

**Example 2:**
```
Input: head = [1,2]
Output: [2,1]
```

**Example 3:**
```
Input: head = []
Output: []
```

## Constraints

- The number of nodes in the list is in the range [0, 5000].
- -5000 <= Node.val <= 5000

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(n)

**Space Complexity:** O(1)

**Key Idea:** Iterate through the list, reversing each node's next pointer to point to the previous node, using three pointers: prev, curr, and next.
