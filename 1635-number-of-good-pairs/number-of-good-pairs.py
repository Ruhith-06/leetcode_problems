class Solution:
    def numIdenticalPairs(self, nums: list[int]) -> int:
        n = len(nums)
        i = 0
        c = 0

        while i < n:
            j = i + 1
            while j < n:
                if nums[i] == nums[j]:
                    c += 1
                j += 1
            i += 1

        return c