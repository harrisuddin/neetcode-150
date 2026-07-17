# Heap / Priority Queue

Efficient access to min/max element. K-largest/smallest problems. Two-heap median tracking.

## Problems

| # | Problem | Difficulty | Pattern |
|---|---------|-----------|---------|
| 1 | [Kth Largest Element in a Stream](./easy/kth-largest-element-in-a-stream/README.md) | Easy | Min Heap |
| 2 | [Last Stone Weight](./easy/last-stone-weight/README.md) | Easy | Max Heap |
| 3 | [K Closest Points to Origin](./medium/k-closest-points-to-origin/README.md) | Medium | Min Heap |
| 4 | [Kth Largest Element in an Array](./medium/kth-largest-element-in-an-array/README.md) | Medium | Quickselect, Heap |
| 5 | [Task Scheduler](./medium/task-scheduler/README.md) | Medium | Max Heap, Greedy |
| 6 | [Design Twitter](./medium/design-twitter/README.md) | Medium | Heap, Design |
| 7 | [Find Median from Data Stream](./hard/find-median-from-data-stream/README.md) | Hard | Two Heaps |

## How to Run Tests

```bash
# Run all tests in this category
pytest problems/09-heap-priority-queue/

# Run tests for a specific difficulty
pytest problems/09-heap-priority-queue/easy/

# Run tests for a specific problem
pytest problems/09-heap-priority-queue/easy/kth-largest-element-in-a-stream/
```
