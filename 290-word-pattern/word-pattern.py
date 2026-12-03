class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        d = {}
        sett = set()
        l = s.split()

        if len(l) != len(pattern):
            return False

        for i in range(len(l)):
            if l[i] not in d:
                if pattern[i] not in sett:
                    d[l[i]] = pattern[i]
                    sett.add(pattern[i])
                else:
                    return False
            else:
                if d[l[i]] != pattern[i]:
                     return False
        return True