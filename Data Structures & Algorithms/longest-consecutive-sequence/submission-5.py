class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        s = set(nums)
        length = 1
        maxLength = 0
        nextNum = 0

        for num in nums:
            if num - 1 in s:
                continue
            nextNum = num + 1
            while nextNum in s:
                length += 1
                nextNum += 1
            maxLength = max(length, maxLength)
            length = 1
        return maxLength