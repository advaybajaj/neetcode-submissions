class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        
        n = len(edges)
        parents = list(range(n+1))

        def find(node):
            while parents[node] != node:
                node = parents[node]
            return node

        def union(node1, node2):
            root1, root2 = find(node1), find(node2)
            if root1 == root2:
                return False
            parents[root2] = root1
            return True

        for a, b in edges:
            if not union(a, b):
                return [a, b]