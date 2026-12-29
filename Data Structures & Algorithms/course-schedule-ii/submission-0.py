from collections import deque
class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:

        prereqToCourses = {c: [] for c in range(numCourses)}
        indegrees = {c: 0 for c in range(numCourses)}
        for c, p in prerequisites:
            prereqToCourses[p].append(c)
            indegrees[c] += 1
        

        zero_indegree_nodes = deque()
        for c in indegrees:
            if indegrees[c] == 0:
                zero_indegree_nodes.append(c)
            

        ordering = []
        while zero_indegree_nodes:
            c = zero_indegree_nodes.popleft()
            ordering.append(c)
            for n in prereqToCourses[c]:
                indegrees[n] -= 1
                if indegrees[n] == 0:
                    zero_indegree_nodes.append(n)

        return ordering if numCourses == len(ordering) else []