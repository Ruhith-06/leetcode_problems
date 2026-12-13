class Solution:
    def decrypt(self, code: list[int], k: int) -> list[int]:
        
        l = len(code)
        if k == 0:
            return [0] * l
        x = code.copy()
        if k > 0:
            for i in range(l):
                total = 0
                for j in range(1,k+1):
                    total += x[(i+j)%l]
                code[i] = total
        if k < 0:
            for i in range(l):
                total = 0
                for j in range(1,(-k+1)):
                    total += x[(i-j)%l]
                code[i] = total

        return code