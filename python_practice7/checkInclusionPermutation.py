# Given two strings s1 and s2 return true if s2 contains the permutation of s1.
# In other words, one of s1 's permutations is the substring of s2.

# Example
# 1:
#
# Input: s1 = "ab", s2 = "eidbaooo"
# Output: true
# Explanation: s2
# contains
# one
# permutation
# of
# s1("ba").
class Solution:
    def checkInclusionSol1(self, s1: str, s2: str) -> bool:

        def isPermute(s ,t):
            if len(s) != len(t):
                return False
            if s == t:
                return True
            from collections import Counter
            s = Counter(s)
            t = Counter(t)
            # returns true if s and t have all the same characters in the same frequency(e.g. 'a' occurs twice in both s and t)
            return s == t


        size = len(s1)
        for i in range(len(s2)):
            window = s2[i:i+size]
            if isPermute(s1,window):
                return True

        return False

    def checkInclusionSol2(self, s1: str, s2: str) -> bool:
        c1 = [0 for i in range(26)]

        for i in s1:
            c1[ord(i) - ord('a')] = c1[ord(i) - ord('a')] + 1
        def isPermute(s ,t):
            c2 = [0 for i in range(26)]
            if len(s) != len(t):
                return False
            if s == t:
                return True
            for j in t:
                c2[ord(j) - ord('a')] = c2[ord(j) - ord('a')] + 1
            return c1 == c2

          # returns true if s and t have all the same characters in the same frequency(e.g. 'a' occurs twice in both s and t


        size = len(s1)
        for i in range(len(s2)):
            window = s2[i:i+size]
            if isPermute(s1,window):
                return True

        return False

a = Solution()

print(a.checkInclusionSol2("abcv","aacavb"))