class Solution:
    def maxAbsoluteSum(self, nums: list[int]) -> int:
        maxx = 0
        summ = 0
        minn = 0

        for i in range(len(nums)):
            summ += nums[i]
            maxx = max(maxx, summ)
            minn = min(minn, summ)

        return maxx - minn