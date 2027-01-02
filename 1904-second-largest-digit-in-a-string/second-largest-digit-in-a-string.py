class Solution:
    def secondHighest(self, s: str) -> int:
        l=[]
        for i in s:
            if i.isdigit():
                l.append(int(i))
                
        if len(l)<2:
            return -1

        l.sort(reverse=True)
        ma=l[0]
        for j in l:
            if j<ma:
                return j
        return -1