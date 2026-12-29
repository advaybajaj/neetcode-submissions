from collections import deque
class Solution:
    def solve(self, board: List[List[str]]) -> None:
        
        rows = len(board)
        cols = len(board[0])
        
        q = deque()

        for i in range(rows):
            for j in range(cols):
                if (i==0 or i==rows-1 or j==0 or j==cols-1) and board[i][j]=="O":
                    q.append((i, j))
                    board[i][j] = "#"

        seen = set() # i dont think needed?
        while q:
            x, y = q.popleft()
            for dx, dy in [(0,1), (1,0), (-1,0), (0,-1)]:
                nx, ny = x+dx, y+dy
                if (nx, ny) not in seen and nx>=0 and nx<rows and ny>=0 and ny<cols:
                    seen.add((nx, ny))
                    if board[nx][ny] == "O":
                        q.append((nx, ny))
                        board[nx][ny] = "#"
                    
        for i in range(rows):
            for j in range(cols):
                if board[i][j]=="O":
                    board[i][j] = "X"
                if board[i][j]=="#":
                    board[i][j] = "O"