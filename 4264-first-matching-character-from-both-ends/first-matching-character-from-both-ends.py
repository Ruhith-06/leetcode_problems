class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        i = 0
        l = len(s)
        while(i <= (l//2)):
            if s[i] == s[l-i-1]:
                return i
            i += 1
            
        return -1