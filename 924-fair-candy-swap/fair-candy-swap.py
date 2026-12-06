class Solution(object):
    def fairCandySwap(self, aliceSizes, bobSizes):
        """
        :type aliceSizes: List[int]
        :type bobSizes: List[int]
        :rtype: List[int]
        """
        a = sum(aliceSizes)
        b = sum(bobSizes)
        s = set(bobSizes)
        diff = (a - b) // 2
        for x in aliceSizes:
            y = x - diff
            if y in s:
                return [x, y]
        