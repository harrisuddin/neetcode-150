from collections import defaultdict


class Solution:
    def groupAnagrams(self, arr: list[str]) -> list[list[str]]:

        if not arr: return []

        if len(arr) <= 1: return [arr]

        # sort each string inside arr
        sortedArr = ["".join(sorted(x)) for x in arr]
        res = defaultdict(list)

        for i, anagram in enumerate(sortedArr):
            res[anagram].append(arr[i])

        return list(res.values())

        