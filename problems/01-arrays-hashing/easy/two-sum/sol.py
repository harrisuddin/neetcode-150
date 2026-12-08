from collections import defaultdict


class Solution:
    def twoSum(self, arr: list, target: int) -> list | None:
        hashmap = defaultdict()        
        for i, elem in enumerate(arr):
            if target - elem in hashmap:
                return [hashmap[target - elem], i]

            hashmap[elem] = i
            
        return None