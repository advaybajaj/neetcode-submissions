from collections import deque
class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:

        inf = 2147483647
        rows = len(grid)
        cols = len(grid[0])

        q = deque()
        
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 0:
                    q.append((i, j))

        while q:
            x, y = q.popleft()
            
            for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                nx, ny = x + dx, y + dy
                if 0 <= nx < rows and 0 <= ny < cols and grid[nx][ny] == inf:
                    grid[nx][ny] = grid[x][y] + 1
                    q.append((nx, ny))