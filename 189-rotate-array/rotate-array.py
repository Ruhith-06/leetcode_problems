class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        i=len(nums)
        k=k%i
        nums.reverse()
        l=0
        r=k-1
        while l<r:
            nums[l]=nums[l]^nums[r]
            nums[r]=nums[l]^nums[r]
            nums[l]=nums[l]^nums[r]
            l+=1
            r-=1
        l=k
        r=i-1
        while l<r:
            nums[l]=nums[l]^nums[r]
            nums[r]=nums[l]^nums[r]
            nums[l]=nums[l]^nums[r]
            l+=1
            r-=1
        return nums