# Maximum Subarray

| | |
|---|---|
| **LeetCode ID** | 53 |
| **Difficulty** | Medium |
| **Category** | Greedy |
| **Pattern** | Kadane's Algorithm |
| **LeetCode URL** | https://leetcode.com/problems/maximum-subarray/ |

## Problem

Given an integer array nums, find the subarray with the largest sum, and return its sum. A subarray is a contiguous part of the array.

## Examples

**Example 1:**
```
Input: nums = [-2,1,-3,4,-1,2,1,-5,4]
Output: 6
Explanation: The subarray [4,-1,2,1] has the largest sum 6.
```

**Example 2:**
```
Input: nums = [1]
Output: 1
```

**Example 3:**
```
Input: nums = [5,4,-1,7,8]
Output: 23
```

## Constraints

- 1 <= nums.length <= 10^5
- -10^4 <= nums[i] <= 10^4

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(n)

**Space Complexity:** O(1)

**Key Idea:** Kadane's algorithm: track current sum and max sum. If current sum goes negative, reset to 0.
