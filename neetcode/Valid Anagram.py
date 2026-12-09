"""Given two strings s and t, return true if the two strings are anagrams of each other, otherwise return false.

Two strings are anagrams if they contain the same characters, with each character appearing the same number of times, regardless of order."""


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        ls = []
        lt = []
        for i in s:
            ls.append(i)
        for i in t:
            lt.append(i)
        ls.sort()
        lt.sort()
        count = 0
        if len(ls) != len(lt):
            return False
        while count < len(ls) and count < len(lt):
            if ls[count] != lt[count]:
                return False
            count += 1

        return True