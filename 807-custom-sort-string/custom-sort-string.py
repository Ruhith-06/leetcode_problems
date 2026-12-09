class Solution:
    def customSortString(self, order: str, s: str) -> str:
        l = []
        l2 = []
        s = list(s)
        for i in order:
            while i in s:
                l.append(i)
                s.remove(i)

        l.extend(s)
        return "".join(l)
        