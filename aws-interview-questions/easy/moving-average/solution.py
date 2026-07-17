"""
Moving Average from Data Stream (LeetCode 346)

Given a stream of integers and a window size, calculate the moving average of
all integers in the sliding window.

Implement the MovingAverage class:
- MovingAverage(int size) initializes the object with the size of the window.
- float next(int val) adds the next value to the stream and returns the moving
  average of the last size values.

Time Complexity: O(1) per next call
Space Complexity: O(size) for the window
"""

from collections import deque


class MovingAverage:
    def __init__(self, size: int):
        self._size = size
        self._window = deque()
        self._sum = 0

    def next(self, val: int) -> float:
        self._window.append(val)
        self._sum += val
        if len(self._window) > self._size:
            self._sum -= self._window.popleft()
        return self._sum / len(self._window)
