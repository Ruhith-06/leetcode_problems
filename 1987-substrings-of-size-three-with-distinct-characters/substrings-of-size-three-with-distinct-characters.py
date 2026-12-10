class Solution:
    def countGoodSubstrings(self, s: str) -> int:
        k = 3
        c = 0
        for i in range(len(s)):
            a = s[i:k+i]
            d = {}
            for j in a:
                if j not in d:
                    d[j] = 1
                else:
                    d[j] += 1
            if len(d) == k:
                c += 1
        return c