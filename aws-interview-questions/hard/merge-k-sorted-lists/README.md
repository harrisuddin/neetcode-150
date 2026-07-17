# Merge k Sorted Lists

| | |
|---|---|
| **LeetCode ID** | 23 |
| **Difficulty** | Hard |
| **Category** | AWS Interview Questions |
| **Pattern** | Divide & Conquer, Heap |
| **AWS Relevance** | Merging sorted log streams, Kinesis shard aggregation |

## Problem

You are given an array of `k` linked-lists `lists`, each linked-list is sorted
in ascending order. Merge all the linked-lists into one sorted linked-list and
return its head.

## Examples

**Example 1:**
```
Input: lists = [[1,4,5],[1,3,4],[2,6]]
Output: [1,1,2,3,4,4,5,6]
```

**Example 2:**
```
Input: lists = []
Output: []
```

**Example 3:**
```
Input: lists = [[]]
Output: []
```

## Constraints

- k == lists.length
- 0 <= k <= 10^4
- 0 <= lists[i].length <= 500
- -10^4 <= lists[i][j] <= 10^4
- lists[i] is sorted in ascending order
- The sum of lists[i].length will not exceed 10^4

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(N log K) where N is total nodes and K is number of lists
**Space Complexity:** O(K) for the heap
**Key Idea:** Push the head of each non-empty list into a min-heap. Repeatedly
pop the smallest node, append it to the result, and push its next node back
into the heap. This always merges the globally smallest available element.
