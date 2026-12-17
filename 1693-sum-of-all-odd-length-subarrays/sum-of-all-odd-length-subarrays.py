class Solution:
    def sumOddLengthSubarrays(self, arr: list[int]) -> int:
        total = 0
        for i in range(len(arr)):
            for j in range(i,len(arr)):
                 if (j - i + 1) % 2 != 0:
                    for k in range(i, j + 1):
                        total += arr[k]
        return total

                