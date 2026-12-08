class Solution:
    def sortColors(self, nums: list[int]) -> None:
        b = [0] * (max(max(nums)+1,len(nums)))
        for i in nums:
            b[i] += 1
        idx = 0
        for i in range(len(b)):
            while(b[i] > 0):
                nums[idx] = i
                b[i] -= 1
                idx += 1
