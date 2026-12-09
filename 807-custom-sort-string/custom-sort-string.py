class Solution:
    def customSortString(self, order: str, s: str) -> str:
        freq = [0] * 26
        for i in s:
            freq[ord(i)-97] += 1

        ans = ""

        for i in order:
            idx = ord(i) - 97
            ans += i * freq[idx]
            freq[idx] = 0
        
        for i in range(26):
            if freq[i] > 0:
                ans += chr(i+97) * freq[i]
        return ans