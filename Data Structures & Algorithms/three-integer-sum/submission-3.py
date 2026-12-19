class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        nums.sort()

        s = set()

        for i, num in enumerate(nums):

            l = i+1
            r = len(nums) - 1

            while l < r:
                holdSum = num + nums[l] + nums[r]
                if holdSum == 0:
                    s.add(tuple(sorted((num, nums[l], nums[r]))))
                    l += 1
                    r -= 1
                elif holdSum > 0:
                    r -= 1
                else:
                    l += 1

        return list(s)
