class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:


        if n != len(edges)+1:
            return False

        parents = list(range(n))

        def find(node):
            while parents[node] != node:
                parents[node] = parents[parents[node]]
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
                return False

        return True