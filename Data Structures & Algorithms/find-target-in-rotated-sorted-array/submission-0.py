class Solution:
    def search(self, nums: List[int], target: int) -> int:
        
        n = len(nums)
        
        l = 0
        r = n - 1

        while l < r:
            m = (l + r) // 2
            if nums[m] > nums[r]:
                l = m + 1
            else:
                r = m
        
        indexOfSmallest = r

        l = 0
        r = n - 1

        while l <= r:
            m = (l + r) // 2
            real = (m + indexOfSmallest) % n
            if nums[real] == target:
                return real
            elif nums[real] > target:
                r = m - 1
            else: 
                l = m + 1

        return -1