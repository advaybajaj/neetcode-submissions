class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        
        parents = list(range(n))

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

        count = n
        for a, b in edges:
            if union(a, b):
                count -= 1

        return count