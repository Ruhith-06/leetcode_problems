
class Solution:
    def shiftingLetters(self, s: str, shifts: list[list[int]]) -> str:
        n = len(s)
        arr = [0] * (n + 1)

        for st, e, d in shifts:
            val = 1 if d == 1 else -1
            arr[st] += val
            arr[e + 1] -= val

        ans = []
        curr = 0

        for i in range(n):
            curr += arr[i]
            x = (ord(s[i]) - 97 + curr) % 26
            ans.append(chr(x + 97))

        return "".join(ans)
