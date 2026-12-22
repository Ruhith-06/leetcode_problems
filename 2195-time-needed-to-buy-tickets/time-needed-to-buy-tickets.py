class Solution:
    def timeRequiredToBuy(self, tickets: list[int], k: int) -> int:
        q = []
        for i in range(len(tickets)):
            q.append([i,tickets[i]])
        
        c = 0
        while q:
            x = q.pop(0)
            x[1] -= 1
            c += 1
            if x[1] > 0:
                q.append(x)
            elif x[0] == k:
                return c
            