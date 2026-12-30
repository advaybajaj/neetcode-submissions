class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        if amount == 0:
            return 0
        
        memo = {}

        def dfs(amt):
            if amt == 0:
                return 0
            if amt < 0:
                return float("inf")
            if amt in memo:
                return memo[amt]

            best = float("inf")
            for c in coins:
                curr = 1 + dfs(amt - c)
                best = min(curr, best)

            memo[amt] = best
            return best

        ans = dfs(amount)
        return ans if ans != float("inf") else -1