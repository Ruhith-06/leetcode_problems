class Solution:
    def destCity(self, paths: list[list[str]]) -> str:
        d = {}

        for u,v in paths:
            if u not in d:
                d[u] = 0
            if v not in d:
                d[v] = 0
        for u,v in paths:
            d[u] += 1
        for i in d:
            if d[i] == 0:
                return i