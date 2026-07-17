"""
Design Circular Queue (LeetCode 622)

Design your implementation of the circular queue. The circular queue is a
linear data structure in which the operations are performed based on FIFO
(First In First Out) principle, and the last position is connected back to
the first position to make a circle. It is also called "Ring Buffer".

One benefit of the circular queue is that we can make use of the spaces in
front of the queue. In a normal queue, once the queue becomes full, we cannot
insert the next element even if there is a space in front of the queue.

Implement the MyCircularQueue class:
- MyCircularQueue(k) initializes the object with the size of the queue to be k.
- bool enQueue(int value) inserts an element into the circular queue. Return
  true if the operation is successful.
- bool deQueue() deletes an element from the circular queue. Return true if
  the operation is successful.
- int Front() gets the front item from the queue. If the queue is empty,
  return -1.
- int Rear() gets the last item from the queue. If the queue is empty,
  return -1.
- bool isEmpty() checks whether the circular queue is empty or not.
- bool isFull() checks whether the circular queue is full or not.

Time Complexity: O(1) for all operations
Space Complexity: O(k)
"""


class MyCircularQueue:
    def __init__(self, k: int):
        self._data = [0] * k
        self._capacity = k
        self._size = 0
        self._head = 0  # index of the front element

    def enQueue(self, value: int) -> bool:
        if self.isFull():
            return False
        tail = (self._head + self._size) % self._capacity
        self._data[tail] = value
        self._size += 1
        return True

    def deQueue(self) -> bool:
        if self.isEmpty():
            return False
        self._head = (self._head + 1) % self._capacity
        self._size -= 1
        return True

    def Front(self) -> int:
        if self.isEmpty():
            return -1
        return self._data[self._head]

    def Rear(self) -> int:
        if self.isEmpty():
            return -1
        tail = (self._head + self._size - 1) % self._capacity
        return self._data[tail]

    def isEmpty(self) -> bool:
        return self._size == 0

    def isFull(self) -> bool:
        return self._size == self._capacity
