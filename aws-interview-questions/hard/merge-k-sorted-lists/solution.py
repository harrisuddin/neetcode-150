"""
Merge k Sorted Lists (LeetCode 23)

You are given an array of k linked-lists lists, each linked-list is sorted in
ascending order. Merge all the linked-lists into one sorted linked-list and
return its head.

Time Complexity: O(N log K) where N is total nodes and K is number of lists
Space Complexity: O(K) for the heap
"""

from typing import List, Optional
import heapq

from lib import ListNode


class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        # Min-heap of (val, list_index, node)
        heap = []
        for i, node in enumerate(lists):
            if node is not None:
                heapq.heappush(heap, (node.val, i, node))

        dummy = ListNode(0)
        tail = dummy

        while heap:
            val, i, node = heapq.heappop(heap)
            tail.next = ListNode(val)
            tail = tail.next
            if node.next is not None:
                heapq.heappush(heap, (node.next.val, i, node.next))

        return dummy.next
