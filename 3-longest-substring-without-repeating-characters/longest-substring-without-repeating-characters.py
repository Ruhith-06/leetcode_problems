class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if (len(s) < 1):
            return 0
        maxm = 0
        r = ""
        for i in range(len(s)):
            if s[i] not in r:
                r += s[i]
            else:
                j = r.index(s[i])
                r = r[j+1:]
                r += s[i]
            maxm = max(maxm,len(r))
        return maxm