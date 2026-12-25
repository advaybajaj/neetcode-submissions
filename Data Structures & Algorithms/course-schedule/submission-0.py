class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        pre = {c: [] for c in range(numCourses)}
        for course, p in prerequisites:
            pre[course].append(p)

        path = set()

        def dfs(c):
            if c in path:
                return False
            if not pre[c]:
                return True
            path.add(c)
            for p in pre[c]:
                if not dfs(p):
                    return False
            path.remove(c)
            pre[c] = []
            return True
        
        for i in range(numCourses):
            if not dfs(i):
                return False
        return True