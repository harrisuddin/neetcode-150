# Design Circular Queue

| | |
|---|---|
| **LeetCode ID** | 622 |
| **Difficulty** | Medium |
| **Category** | AWS Interview Questions |
| **Pattern** | Design, Array |
| **AWS Relevance** | Ring buffer for streaming data, bounded message queues |

## Problem

Design your implementation of the circular queue. The circular queue is a
linear data structure in which the operations are performed based on FIFO
(First In First Out) principle, and the last position is connected back to
the first position to make a circle. It is also called "Ring Buffer".

One benefit of the circular queue is that we can make use of the spaces in
front of the queue. In a normal queue, once the queue becomes full, we cannot
insert the next element even if there is a space in front of the queue.

Implement the `MyCircularQueue` class:
- `MyCircularQueue(k)` initializes the object with the size of the queue to be k.
- `bool enQueue(int value)` inserts an element into the circular queue. Return
  true if the operation is successful.
- `bool deQueue()` deletes an element from the circular queue. Return true if
  the operation is successful.
- `int Front()` gets the front item from the queue. If the queue is empty,
  return -1.
- `int Rear()` gets the last item from the queue. If the queue is empty,
  return -1.
- `bool isEmpty()` checks whether the circular queue is empty or not.
- `bool isFull()` checks whether the circular queue is full or not.

## Examples

**Example 1:**
```
Input:
["MyCircularQueue","enQueue","enQueue","enQueue","enQueue","Rear","isFull",
 "deQueue","enQueue","Rear"]
[[3],[1],[2],[3],[4],[],[],[],[4],[]]
Output: [null,true,true,true,false,3,true,true,true,4]
```

## Constraints

- 1 <= k <= 1000
- 0 <= value <= 1000
- At most 3000 calls will be made to enQueue, deQueue, Front, Rear, isEmpty, and isFull

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(1) for all operations
**Space Complexity:** O(k)
**Key Idea:** Use a fixed-size array with a head pointer and a size counter.
The tail is computed as `(head + size - 1) % capacity`. All operations use
modular arithmetic to wrap around.
