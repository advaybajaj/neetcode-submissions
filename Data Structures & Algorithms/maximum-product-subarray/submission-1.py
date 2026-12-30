class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        
        curMax = nums[0]
        curMin = nums[0]
        res = nums[0]

        for n in nums[1:]:
            options = (n, curMax*n, curMin*n)
            curMax, curMin = max(options), min(options)
            res = max(res, curMax)

        return res