"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        
        d = dict() #old to new

        def dfs(node):
            nonlocal d
            if node in d:
                return d[node]
            new_node = Node(node.val, [])
            d[node] = new_node
            for neighbor in node.neighbors:
                new_node.neighbors.append(dfs(neighbor))
            return d[node]

        return dfs(node) if node else None