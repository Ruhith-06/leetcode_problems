class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        stack = []
        d = {}
        
        for i in range(len(nums2)):
            for j in range(i,len(nums2)):
                if nums2[i] < nums2[j]:
                    d[nums2[i]] = nums2[j]
                    break
        for i in nums1:
            if i in d:
                stack.append(d[i])
            else:
                stack.append(-1)
        return stack