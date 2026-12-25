# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque
class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:

        q = deque()
        q.append(root)

        res = []

        while q:
            n = len(q)
            curr = []
            for i in range(n):
                node = q.popleft()
                if node:
                    curr.append(node.val)
                    q.append(node.left)
                    q.append(node.right)
            if curr:
                res.append(curr[-1])

        return res