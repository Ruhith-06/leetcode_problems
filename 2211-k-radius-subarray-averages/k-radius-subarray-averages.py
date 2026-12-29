class Solution:
    def getAverages(self, nums: list[int], k: int) -> list[int]:

        n = len(nums)
        l = [-1] * n

        if k == 0:
            return nums

        window = 2 * k + 1  #Valid window size
        
        if window > n:
            return l

        summ = sum(nums[:window])

        l[k] = summ // window

        for i in range(window, n):
            summ = summ + nums[i]
            summ = summ - nums[i-window]
            l[i-k] = summ // window

        return l