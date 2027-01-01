# 130. Surrounded Regions
# https://leetcode.com/problems/surrounded-regions/

class Solution:
    def BFS(self,board,i,j,visited,rows,cols,ans=None):
        queue=[]
        queue.append((i,j))
        visited[i][j]=True
        direc=[[0,-1],[-1,0],[0,1],[1,0]]
        while(queue):
            x,y=queue.pop(0)
            if(ans):
                board[x][y]="X"
            for d in direc:
                tempx=x+d[0]
                tempy=y+d[1]
                if(tempx>=0 and tempx<rows and tempy>=0 and tempy<cols and not visited[tempx][tempy] and board[tempx][tempy]=="O"):
                    queue.append((tempx,tempy))
                    visited[tempx][tempy]=True
    def solve(self, board: list[list[str]]) -> None:
        rows=len(board)
        cols=len(board[0])
        visited=[[False]*cols for _ in range(rows)]
        ans=[0]
        for i in range(0,cols):
            if(not visited[0][i] and board[0][i]=="O"):
                self.BFS(board,0,i,visited,rows,cols)
            if(not visited[rows-1][i] and board[rows-1][i]=="O"):
                self.BFS(board,rows-1,i,visited,rows,cols)
        for i in range(0,rows):
            if(not visited[i][0] and board[i][0]=="O"):
                self.BFS(board,i,0,visited,rows,cols)
            if(not visited[i][cols-1] and board[i][cols-1]=="O"):
                self.BFS(board,i,cols-1,visited,rows,cols)
        for i in range(1,rows-1):
            for j in range(1,cols-1):
                if(not visited[i][j] and board[i][j]=="O"):
                    self.BFS(board,i,j,visited,rows,cols,ans)
