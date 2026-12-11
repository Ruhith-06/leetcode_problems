class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        v = ""
        for i in s:
            r = ""

            num = ""
            if i != ']':
                stack.append(i)
            else:
                while stack[-1] != '[':
                    r = stack.pop() + r
                stack.pop()
                while stack and stack[-1].isdigit():
                    num = stack.pop() + num
                v = r * int(num)
                for ch in v:
                    stack.append(ch)
        return "".join(stack)               