class Solution:
    def validPalindrome(self, s: str) -> bool:

        if s == s[::-1]:
            return True
        i = 0
        j = len(s)-1
        x = 0
        while(i<j):
            if s[i] == s[j]:
                i += 1
                j -= 1
            else:
                a = s[i:j]
                b = s[i+1:j+1]
                if a == a[::-1] or b == b[::-1]:
                    return True
                else:
                    return False
        return True