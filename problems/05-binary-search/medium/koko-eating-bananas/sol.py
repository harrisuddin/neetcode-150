from math import ceil

class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        low = 1
        high = max(piles)

        while low <= high:
            k = (low + high) // 2
            total_time = sum(ceil(piles[i] / k) for i in range(len(piles)))

            if total_time == h:
                return k
            elif total_time > h:
                low = k + 1
            else:
                high = k - 1

        return -1
