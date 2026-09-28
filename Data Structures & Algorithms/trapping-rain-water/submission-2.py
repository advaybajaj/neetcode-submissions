class Solution:
    def trap(self, height: List[int]) -> int:
        prefix_max = []
        postfix_max = []
        res = 0

        # Prefix maximum
        max_so_far = 0
        for i in range(len(height)):
            prefix_max.append(max_so_far)
            max_so_far = max(max_so_far, height[i])

        # Postfix maximum
        max_so_far = 0
        for i in range(len(height) - 1, -1, -1):
            postfix_max.append(max_so_far)
            max_so_far = max(max_so_far, height[i])

        postfix_max.reverse()

        # Calculate water
        for i in range(len(height)):
            add = min(prefix_max[i], postfix_max[i]) - height[i]
            res += add if add > 0 else 0

        return res