# 1-D Dynamic Programming

Linear state transitions. Each subproblem depends on a fixed number of previous states.

## Problems

| # | Problem | Difficulty | Pattern |
|---|---------|-----------|---------|
| 1 | [Climbing Stairs](./easy/climbing-stairs/README.md) | Easy | Basic DP |
| 2 | [Min Cost Climbing Stairs](./easy/min-cost-climbing-stairs/README.md) | Easy | Basic DP |
| 3 | [House Robber](./medium/house-robber/README.md) | Medium | Linear DP |
| 4 | [House Robber II](./medium/house-robber-ii/README.md) | Medium | Circular Array DP |
| 5 | [Longest Palindromic Substring](./medium/longest-palindromic-substring/README.md) | Medium | String DP |
| 6 | [Palindromic Substrings](./medium/palindromic-substrings/README.md) | Medium | String DP |
| 7 | [Decode Ways](./medium/decode-ways/README.md) | Medium | String DP |
| 8 | [Coin Change](./medium/coin-change/README.md) | Medium | DP, Greedy |
| 9 | [Maximum Product Subarray](./medium/maximum-product-subarray/README.md) | Medium | DP |
| 10 | [Word Break](./medium/word-break/README.md) | Medium | String DP |
| 11 | [Longest Increasing Subsequence](./medium/longest-increasing-subsequence/README.md) | Medium | DP, Binary Search |
| 12 | [Partition Equal Subset Sum](./medium/partition-equal-subset-sum/README.md) | Medium | Subset Sum DP |

## How to Run Tests

```bash
# Run all tests in this category
pytest problems/13-1-d-dynamic-programming/

# Run tests for a specific difficulty
pytest problems/13-1-d-dynamic-programming/easy/

# Run tests for a specific problem
pytest problems/13-1-d-dynamic-programming/easy/climbing-stairs/
```
