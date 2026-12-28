class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        
        memo = {(m-1, n-1): 1}

        def explore(i, j):
            if (i, j) in memo:
                return memo[(i, j)]
            if i>=m or j>=n:
                return 0
            memo[(i, j)] = explore(i+1, j) + explore(i, j+1)
            return memo[(i, j)]

        return explore(0, 0)