class Solution:
    def addStrings(self, num1: str, num2: str) -> str:
        i = len(num1) - 1
        j = len(num2) - 1

        carry = 0
        result = ""

        while i >= 0 or j >= 0 or carry:
            if i >= 0:
                n1 = int(num1[i])
            else:
                n1 = 0

            if j >= 0:
                n2 = int(num2[j])
            else:
                n2 = 0
            total = n1 + n2 + carry
            digit = total % 10
            carry = total // 10
            result = str(digit) + result
            i -= 1
            j -= 1
        return result
        