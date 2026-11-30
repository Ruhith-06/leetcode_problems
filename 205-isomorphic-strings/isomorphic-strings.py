class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        d = {}
        used = set()
        for i in range(len(s)):
            if s[i] not in d:
                if t[i] not in used:
                    d[s[i]] = t[i]
                    used.add(t[i])
                else:
                    return False
            else:
                if d[s[i]] != t[i]:
                    return False
        return True
                