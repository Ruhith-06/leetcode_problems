class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        l = len(s1)
        if l > len(s2):
            return False
            
        ss1 = list(s1)
        ss1.sort()
        
        for i in range(len(s2)):
            w = s2[i:l+i]
            w1 = list(w)
            w1.sort()
            
            if ss1 == w1:
                return True
        return False