class Solution:
    def numDecodings(self, s: str) -> int:

        memo = {}

        def read(i):
            if i >= len(s):
                return 1
            if s[i] == "0":
                return 0
            if i in memo:
                return memo[i]

            res = read(i+1)
            if i+1 < len(s) and int(s[i : i+2]) <= 26:
                res += read(i+2)
            memo[i] = res 
            return res

        return read(0)