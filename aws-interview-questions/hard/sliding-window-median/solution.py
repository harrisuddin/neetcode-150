"""
Sliding Window Median (LeetCode 480)

The median is the middle value in an ordered integer list. If the size of the
list is even, there is no middle value. So the median is the mean of the two
middle values.

For examples, if arr = [2,3,4], the median is 3.
If arr = [1,2,3,4], the median is (2 + 3) / 2 = 2.5.

You are given an integer array nums and an integer k. There is a sliding
window of size k which is moving from the very left of the array to the very
right. You can only see the k numbers in the window. Each time the sliding
window moves right by one position. Return the median array for each window
in the array.

Time Complexity: O(N * K) — simple approach using sorted window
Space Complexity: O(K) for the window
"""

from typing import List
import bisect


class Solution:
    def medianSlidingWindow(self, nums: List[int], k: int) -> List[float]:
        result = []
        window = sorted(nums[:k])
        result.append(self._median(window, k))

        for i in range(k, len(nums)):
            # Remove the element that's sliding out
            window.remove(nums[i - k])
            # Insert the new element in sorted order
            bisect.insort(window, nums[i])
            result.append(self._median(window, k))

        return result

    def _median(self, window: list, k: int) -> float:
        if k % 2 == 1:
            return float(window[k // 2])
        else:
            return (window[k // 2 - 1] + window[k // 2]) / 2.0
