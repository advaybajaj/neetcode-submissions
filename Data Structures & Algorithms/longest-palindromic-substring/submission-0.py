class Solution:
    def longestPalindrome(self, s: str) -> str:

        def getPalin(l, r) -> (int, int):
            while l>=0 and r<len(s) and s[l] == s[r]:
                l -= 1
                r += 1
            return (l+1, r-1)

        maxPalin = ""
        
        for i in range(len(s)):
            for a, b in [getPalin(i, i), getPalin(i, i + 1)]:
                if b-a+1 > len(maxPalin):
                    maxPalin = s[a : b+1]

        return maxPalin