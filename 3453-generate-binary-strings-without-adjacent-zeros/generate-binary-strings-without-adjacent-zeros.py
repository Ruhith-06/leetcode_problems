class Solution:
    def validStrings(self, n: int) -> List[str]:
        l = []
        def gen(n,s):
            if len(s) == n:
                l.append(s)
                return
            if len(s) == 0 or s[-1] != "0":
                gen(n,s+"0")
            gen(n,s+"1")
        gen(n,"")
        return l