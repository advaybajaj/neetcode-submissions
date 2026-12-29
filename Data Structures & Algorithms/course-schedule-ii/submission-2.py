from collections import deque
class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:

        # prereqs --> [courses it unlocks]
        prereqToCourses = {c: [] for c in range(numCourses)}

        # number of prereqs needed by each course
        indegrees = [0] * numCourses

        for c, p in prerequisites:
            prereqToCourses[p].append(c)
            indegrees[c] += 1
        
        q = deque(c for c in range(numCourses) if indegrees[c] == 0)
        ordering = []

        while q:
            c = q.popleft()
            ordering.append(c)
            for n in prereqToCourses[c]:
                indegrees[n] -= 1
                if indegrees[n] == 0:
                    q.append(n)

        return ordering if numCourses == len(ordering) else []