# 2-D Dynamic Programming

Grid and string DP. State depends on a 2D table of subproblems.

## Problems

| # | Problem | Difficulty | Pattern |
|---|---------|-----------|---------|
| 1 | [Unique Paths](./medium/unique-paths/README.md) | Medium | Grid DP |
| 2 | [Longest Common Subsequence](./medium/longest-common-subsequence/README.md) | Medium | String DP |
| 3 | [Best Time to Buy and Sell Stock with Cooldown](./medium/best-time-to-buy-and-sell-stock-with-cooldown/README.md) | Medium | State Machine DP |
| 4 | [Coin Change II](./medium/coin-change-ii/README.md) | Medium | Unbounded Knapsack |
| 5 | [Target Sum](./medium/target-sum/README.md) | Medium | Subset Sum DP |
| 6 | [Interleaving String](./medium/interleaving-string/README.md) | Medium | String DP |
| 7 | [Longest Increasing Path in a Matrix](./hard/longest-increasing-path-in-a-matrix/README.md) | Hard | DFS + Memoization |
| 8 | [Distinct Subsequences](./hard/distinct-subsequences/README.md) | Hard | String DP |
| 9 | [Edit Distance](./hard/edit-distance/README.md) | Hard | String DP |
| 10 | [Burst Balloons](./hard/burst-balloons/README.md) | Hard | Interval DP |
| 11 | [Regular Expression Matching](./hard/regular-expression-matching/README.md) | Hard | String DP |

## How to Run Tests

```bash
# Run all tests in this category
pytest problems/14-2-d-dynamic-programming/

# Run tests for a specific difficulty
pytest problems/14-2-d-dynamic-programming/easy/

# Run tests for a specific problem
pytest problems/14-2-d-dynamic-programming/easy/unique-paths/
```
