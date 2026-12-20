class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        dictS, dictT = {}, {}

        for char in range(len(s)):
            dictS[s[char]] = 1 + dictS.get(s[char], 0)
            dictT[t[char]] = 1 + dictT.get(t[char], 0)
        return dictS == dictT