# Maximum Product Subarray

| | |
|---|---|
| **LeetCode ID** | 152 |
| **Difficulty** | Medium |
| **Category** | 1-D Dynamic Programming |
| **Pattern** | DP |
| **LeetCode URL** | https://leetcode.com/problems/maximum-product-subarray/ |

## Problem

Given an integer array nums, find a subarray that has the largest product, and return the product. The test cases are generated so that the answer will fit in a 32-bit integer.

## Examples

**Example 1:**
```
Input: nums = [2,3,-2,4]
Output: 6
Explanation: [2,3] has the largest product 6.
```

**Example 2:**
```
Input: nums = [-2,0,-1]
Output: 0
Explanation: The result cannot be 2, because [-2,-1] is not a subarray.
```

## Constraints

- 1 <= nums.length <= 20
- -10 <= nums[i] <= 10
- The product of any prefix or suffix of nums is guaranteed to fit in a 32-bit integer.

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(n)

**Space Complexity:** O(1)

**Key Idea:** Track both the current max and current min product, because a negative number can flip a min into a max. At each step, update both using the current number, prev max, and prev min.
