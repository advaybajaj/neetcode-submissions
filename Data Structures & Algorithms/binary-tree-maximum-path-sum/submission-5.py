# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        res = root.val

        def gain(node):
            nonlocal res
            if not node:
                return 0
            l = max(gain(node.left),0)
            r = max(gain(node.right),0)
            res = max(res, node.val+l+r)
            return node.val + max(l,r)

        gain(root)
        return res