class Solution:
    def findSmallestSetOfVertices(self, n: int, edges: list[list[int]]) -> list[int]:
        indegree = [0] * (n)
        d = {}
        l = []
        for u,v in edges:
            if u not in d:
                d[u] = 0
            if v not in d:
                d[v] = 0

        for u,v in edges:
            d[v] += 1
        for i in d:
            if d[i] == 0:
                l.append(i)
        return l
