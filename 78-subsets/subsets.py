class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        
        def sub(nums,i,l,ans):
            if i == len(nums):
                ans.append(l.copy())
                return

            l.append(nums[i])
            sub(nums,i+1,l,ans)
            

            l.pop()
            sub(nums,i+1,l,ans)

            return ans
        return sub(nums,0,[],[])



            