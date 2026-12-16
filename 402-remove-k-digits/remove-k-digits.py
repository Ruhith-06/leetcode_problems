class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        if len(num) <= k:
            return "0"

        stack = []

        for digit in num:
            while stack and stack[-1] > digit and k > 0:
                stack.pop()
                k -= 1

            stack.append(digit)

        # Remove remaining digits from the end
        while k > 0 and stack:
            stack.pop()
            k -= 1

        # Convert stack into a string
        ans = "".join(stack)

        # Remove leading zeros
        ans = ans.lstrip("0")

        return ans or "0"