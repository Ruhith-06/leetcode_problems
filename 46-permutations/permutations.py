class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        
        def perm(nums,i,ans):
            if i == len(nums):
                return ans.append(nums.copy())
                

            for j in range(i,len(nums)):
                nums[i] , nums[j] = nums[j] , nums[i]
                perm(nums,i+1,ans)

                nums[i] , nums[j] = nums[j] , nums[i]

            return ans


        return perm(nums,0,[])