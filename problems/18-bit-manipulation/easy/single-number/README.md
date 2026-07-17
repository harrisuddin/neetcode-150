# Single Number

| | |
|---|---|
| **LeetCode ID** | 136 |
| **Difficulty** | Easy |
| **Category** | Bit Manipulation |
| **Pattern** | XOR |
| **LeetCode URL** | https://leetcode.com/problems/single-number/ |

## Problem

Given a non-empty array of integers nums, every element appears twice except for one. Find that single one. You must solve it in linear time and constant space.

## Examples

**Example 1:**
```
Input: nums = [2,2,1]
Output: 1
```

**Example 2:**
```
Input: nums = [4,1,2,1,2]
Output: 4
```

**Example 3:**
```
Input: nums = [1]
Output: 1
```

## Constraints

- 1 <= nums.length <= 3 * 10^4
- -3 * 10^4 <= nums[i] <= 3 * 10^4
- Each element appears twice except for one.

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(n)

**Space Complexity:** O(1)

**Key Idea:** XOR all numbers together. Duplicates cancel out (a ^ a = 0), leaving the single number.
