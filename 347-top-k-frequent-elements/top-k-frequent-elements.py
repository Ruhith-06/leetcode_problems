class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        d = {}
        for i in nums:
            if i in d:
                d[i] += 1
            else:
                d[i] = 1
        l=[]
        for j in d:
            l.append(j)
        l.sort(key = lambda x : d[x] , reverse = True)
        return l[:k]