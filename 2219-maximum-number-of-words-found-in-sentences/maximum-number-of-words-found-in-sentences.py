class Solution:
    def mostWordsFound(self, sentences: list[str]) -> int:
        maxi = 0
        for i in sentences:
            c = 0
            for j in i:
                if j == " ":
                    c += 1
            maxi = max(maxi,c)
            
        return maxi + 1