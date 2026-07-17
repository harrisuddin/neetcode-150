# Sliding Window

Maintain a window of elements that satisfies a condition. Expand/contract the window as you iterate.

## Problems

| # | Problem | Difficulty | Pattern |
|---|---------|-----------|---------|
| 1 | [Best Time to Buy and Sell Stock](./easy/best-time-to-buy-and-sell-stock/README.md) | Easy | Single Pass |
| 2 | [Longest Substring Without Repeating Characters](./medium/longest-substring-without-repeating-characters/README.md) | Medium | Variable Window |
| 3 | [Longest Repeating Character Replacement](./medium/longest-repeating-character-replacement/README.md) | Medium | Variable Window |
| 4 | [Permutation in String](./medium/permutation-in-string/README.md) | Medium | Fixed Window |
| 5 | [Minimum Window Substring](./hard/minimum-window-substring/README.md) | Hard | Variable Window |
| 6 | [Sliding Window Maximum](./hard/sliding-window-maximum/README.md) | Hard | Deque, Fixed Window |

## How to Run Tests

```bash
# Run all tests in this category
pytest problems/03-sliding-window/

# Run tests for a specific difficulty
pytest problems/03-sliding-window/easy/

# Run tests for a specific problem
pytest problems/03-sliding-window/easy/best-time-to-buy-and-sell-stock/
```
