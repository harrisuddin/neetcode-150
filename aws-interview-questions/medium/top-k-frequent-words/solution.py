"""
Top K Frequent Words (LeetCode 692)

Given an array of strings words and an integer k, return the k most frequent
strings. Return the answer sorted by the frequency from highest to lowest.
Sort the words with the same frequency by their lexicographical order.

Time Complexity: O(N log K) where N is the number of words
Space Complexity: O(N)
"""

from typing import List
from collections import Counter
import heapq


class Solution:
    def topKFrequentWords(self, words: List[str], k: int) -> List[str]:
        counts = Counter(words)

        # Use a min-heap of size k. Store (-freq, word) so that:
        # - lower frequency is at the top (evicted first)
        # - for equal frequency, lexicographically larger word is at top
        heap = []
        for word, freq in counts.items():
            heapq.heappush(heap, (-freq, word))

        result = []
        for _ in range(k):
            result.append(heapq.heappop(heap)[1])
        return result
