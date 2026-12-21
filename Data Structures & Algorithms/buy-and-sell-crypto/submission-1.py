class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        curr_profit = 0
        max_profit = 0

        l = 0

        for r in range(len(prices)):

            while l < len(prices)-1 and prices[l] > prices[r]:
                l += 1
            if prices[l] <= prices[r]:
                curr_profit = prices[r] - prices[l]
                max_profit = max(max_profit, curr_profit)

        return max_profit