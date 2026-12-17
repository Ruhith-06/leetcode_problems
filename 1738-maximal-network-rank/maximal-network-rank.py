class Solution:
    def maximalNetworkRank(self, n: int, roads: list[list[int]]) -> int:
        maxi = 0
        
        indegree = [0] * n
        connections = set()

        for u,v in roads:
            indegree[u] += 1
            indegree[v] += 1
            connections.add((u,v))
            connections.add((v,u))
        
        for i in range(n):
            for j in range(i+1,n):
                rank = indegree[i] + indegree[j]

                if (i,j) in connections:
                    rank -= 1
                maxi = max(maxi,rank)
        return maxi