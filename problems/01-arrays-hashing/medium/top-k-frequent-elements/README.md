# Top K Frequent Elements

| | |
|---|---|
| **LeetCode ID** | 347 |
| **Difficulty** | Medium |
| **Category** | Arrays & Hashing |
| **Pattern** | Heap, Hash Map |
| **LeetCode URL** | https://leetcode.com/problems/top-k-frequent-elements/ |

## Problem

Given an integer array nums and an integer k, return the k most frequent elements. You may return the answer in any order. The solution should run in better than O(n log n) time.

## Examples

**Example 1:**
```
Input: nums = [1,1,1,2,2,3], k = 2
Output: [1,2]
```

**Example 2:**
```
Input: nums = [1], k = 1
Output: [1]
```

## Constraints

- 1 <= nums.length <= 10^5
- -10^4 <= nums[i] <= 10^4
- k is in the range [1, the number of unique elements in the array]
- It is guaranteed that the answer is unique.

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(n log k)

**Space Complexity:** O(n)

**Key Idea:** Count frequencies with a hash map, then use a min-heap of size k to keep the k most frequent elements.
