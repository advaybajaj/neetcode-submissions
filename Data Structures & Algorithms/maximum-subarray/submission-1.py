class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        
        best = nums[0]
        running_sum = 0

        for num in nums:
            if running_sum < 0:
                running_sum = 0
            running_sum += num
            best = max(best, running_sum)
        
        return best