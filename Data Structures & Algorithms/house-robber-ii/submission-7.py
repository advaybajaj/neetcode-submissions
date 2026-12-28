class Solution:
    def rob(self, nums: List[int]) -> int:

        if len(nums) == 0:
            return 0
        if len(nums) == 1:
            return nums[0]

        def possible(lst):
            next1, next2 = 0, 0
            for i in range(len(lst)-1, -1, -1):
                next1, next2 = max(lst[i]+next2, next1), next1
            return next1

        return max(possible(nums[1:]), possible(nums[:-1]))