class Solution:
    def findChampion(self, n: int, edges: List[List[int]]) -> int:
        d = {}
        l = []
        for i in range(n):
            d[i]=0
        for u,v in edges:
            d[v] += 1
        
        for i in d:
            if d[i] == 0:
                l.append(i)
        if len(l) == 1:
            return l[0]
        return -1