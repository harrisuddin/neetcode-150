# Missing Number

| | |
|---|---|
| **LeetCode ID** | 268 |
| **Difficulty** | Easy |
| **Category** | Bit Manipulation |
| **Pattern** | XOR/Math |
| **LeetCode URL** | https://leetcode.com/problems/missing-number/ |

## Problem

Given an array nums containing n distinct numbers in the range [0, n], return the only number in the range that is missing from the array.

## Examples

**Example 1:**
```
Input: nums = [3,0,1]
Output: 2
```

**Example 2:**
```
Input: nums = [0,1]
Output: 2
```

**Example 3:**
```
Input: nums = [9,6,4,2,3,5,7,0,1]
Output: 8
```

## Constraints

- n == nums.length
- 1 <= n <= 10^4
- 0 <= nums[i] <= n
- All the numbers of nums are unique.

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(n)

**Space Complexity:** O(1)

**Key Idea:** XOR all indices and all values. The result is the missing number. Alternatively, use sum formula n*(n+1)/2 - sum(nums).
