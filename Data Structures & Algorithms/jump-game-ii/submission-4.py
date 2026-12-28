class Solution:
    def jump(self, nums: List[int]) -> int:

        count = 0
        l, r = 0, 0

        while r < len(nums)-1:
            reach = max(nums[i]+i for i in range(l, r+1))
            l, r = r+1, reach
            count += 1
        
        return count