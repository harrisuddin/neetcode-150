class Solution:
    def containsDuplicate(self, arr: list) -> bool:
        hashset = set()

        for elem in arr:
            if elem in hashset:
                return True
            hashset.add(elem)

        return False