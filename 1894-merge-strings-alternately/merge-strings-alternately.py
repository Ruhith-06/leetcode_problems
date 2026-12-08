class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        l = []
        lenn = min(len(word1),len(word2))
        for i in range(lenn):
            l.append(word1[i])
            l.append(word2[i])
            
        if len(word1) > len(word2):
            l.append(word1[len(word2):])
        else:
            l.append(word2[len(word1):])
        return "".join(l)
