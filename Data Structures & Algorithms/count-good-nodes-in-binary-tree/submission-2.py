# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:

        count = 0

        def helper(node, max_yet):
            nonlocal count
            if node.val >= max_yet:
                count += 1
            max_yet = max(node.val, max_yet)

            if node.left:
                helper(node.left, max_yet)
            if node.right:
                helper(node.right, max_yet)
                
        
        helper(root, float('-inf'))
        return count