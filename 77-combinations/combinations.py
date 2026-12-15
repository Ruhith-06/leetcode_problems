class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        
        def comb(n,i,ans,l):
            if len(l) == k:
                ans.append(l.copy())
                return 

            for j in range(i,n+1):
                l.append(j)
                comb(n,j+1,ans,l)
                l.pop()
            return ans
        return comb(n,1,[],[])