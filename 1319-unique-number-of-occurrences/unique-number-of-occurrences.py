class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:

        d={}
        for i in arr:
            if i not in d:
                d[i]=1
            else:
                d[i]+=1

        l=[]
        for j in d:
            if d[j] not in l:
                l.append(d[j])
            else:
                return False
        return True
        