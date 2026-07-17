# Target Sum

| | |
|---|---|
| **LeetCode ID** | 494 |
| **Difficulty** | Medium |
| **Category** | 2-D Dynamic Programming |
| **Pattern** | Subset Sum DP |
| **LeetCode URL** | https://leetcode.com/problems/target-sum/ |

## Problem

You are given an integer array nums and an integer target. You want to build an expression out of nums by adding one of the symbols '+' and '-' before each integer in nums and then concatenate all the integers. Return the number of different expressions that you can build, which evaluates to target.

## Examples

**Example 1:**
```
Input: nums = [1,1,1,1,1], target = 3
Output: 5
Explanation: There are 5 ways to assign symbols to make the sum of nums be target 3.
-1 + 1 + 1 + 1 + 1 = 3
+1 - 1 + 1 + 1 + 1 = 3
+1 + 1 - 1 + 1 + 1 = 3
+1 + 1 + 1 - 1 + 1 = 3
+1 + 1 + 1 + 1 - 1 = 3
```

**Example 2:**
```
Input: nums = [1], target = 1
Output: 1
```

## Constraints

- 1 <= nums.length <= 20
- 0 <= nums[i] <= 1000
- 0 <= sum(nums[i]) <= 1000
- -1000 <= target <= 1000

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(n * sum)

**Space Complexity:** O(sum)

**Key Idea:** Convert to subset sum: let P be the positive subset. We need sum(P) = (total + target) / 2. Then count subsets that sum to this value using DP.
