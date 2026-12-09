class Solution:
    def frequencySort(self, s: str) -> str:
        freq = [0]*128
        v = ""

        for i in range(len(s)):
            freq[ord(s[i])] += 1

        for i in range(len(freq)):
            a = max(freq)
            idx = freq.index(a)

            if a == 0:
                break

            v += chr(idx) * freq[idx]

            freq[idx] = 0

        return v