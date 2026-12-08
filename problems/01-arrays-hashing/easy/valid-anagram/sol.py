from collections import defaultdict


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t): return False

        hashset = defaultdict(int)
        
        for letter in s:
            hashset[letter] += 1

        for letter in t:
            if letter not in hashset or hashset[letter] == 0:
                return False
            hashset[letter] -= 1

        return True

        
