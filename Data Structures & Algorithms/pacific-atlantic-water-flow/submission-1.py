from collections import deque
class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        
        rows = len(heights)
        cols = len(heights[0])

        def bfs(q):
            seen = set()
            for node in q:
                seen.add(node)
            while q:
                x, y = q.popleft()
                for dx, dy in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
                    nx, ny = x+dx, y+dy
                    if nx<0 or nx>=rows or ny<0 or ny>=cols:
                        continue
                    if heights[nx][ny] >= heights[x][y]:
                        if (nx, ny) not in seen:
                            seen.add((nx, ny))
                            q.append((nx, ny))
            return seen

        pac_cells = deque()
        atl_cells = deque()

        for i in range(rows):
            for j in range(cols):
                if i==0 or j==0:
                    pac_cells.append((i, j))
                if i==rows-1 or j==cols-1:
                    atl_cells.append((i, j))

        pacific = bfs(pac_cells)
        atlantic = bfs(atl_cells)

        res = []

        for x, y in pacific:
            if (x, y) in atlantic:
                res.append([x, y])

        return res