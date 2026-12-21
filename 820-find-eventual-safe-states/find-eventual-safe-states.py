class Solution:
    def eventualSafeNodes(self, graph: list[list[int]]) -> list[int]:
        d = {}
        for i in range(len(graph)):
            d[i] = graph[i]
        d2 = {}
        for i in range(len(graph)):
            d2[i] = []
        for u in d:
            for v in d[u]:
                d2[v].append(u)
        
        d3={}
        for u in d2:  #creating a dict of vertexes with '0's
            d3[u]=0
        for u in d2:
            for v in d2[u]:  #calculating indegree values
                d3[v]+=1
        print("Indegree of each vertex:",d3)

        q=[]
        for i in d2:
            if d3[i]==0:  #Finding vertex with 0-indegree
                q.append(i)
        print(q)

        ans=[]
        while q:
            data=q.pop(0)
            ans.append(data)
            for i in d2[data]:
                d3[i]-=1
                if d3[i]==0:
                    q.append(i)
        return sorted(ans)
