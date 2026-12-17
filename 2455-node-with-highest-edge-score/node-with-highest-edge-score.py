class Solution:
    def edgeScore(self, edges: list[int]) -> int:

        lst = [0] * len(edges)
        for i in range(len(edges)):
            lst[edges[i]] += i
        return lst.index(max(lst))