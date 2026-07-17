# Moving Average from Data Stream

| | |
|---|---|
| **LeetCode ID** | 346 |
| **Difficulty** | Easy |
| **Category** | AWS Interview Questions |
| **Pattern** | Queue, Design |
| **AWS Relevance** | CloudWatch custom metrics, rolling throughput analytics |

## Problem

Given a stream of integers and a window size, calculate the moving average of
all integers in the sliding window.

Implement the `MovingAverage` class:
- `MovingAverage(int size)` initializes the object with the size of the window.
- `float next(int val)` adds the next value to the stream and returns the moving
  average of the last `size` values.

## Examples

**Example 1:**
```
Input:
["MovingAverage", "next", "next", "next", "next"]
[[3], [1], [10], [3], [5]]
Output: [null, 1.0, 5.5, 4.66667, 6.0]
```

## Constraints

- 1 <= size <= 1000
- -10^5 <= val <= 10^5
- At most 10^4 calls will be made to next

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(1) per next call
**Space Complexity:** O(size)
**Key Idea:** Maintain a deque bounded by the window size and a running sum.
When the window overflows, evict the oldest element from the front and subtract
it from the running sum.
