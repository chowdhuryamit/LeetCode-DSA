# 1020. Number of Enclaves
# https://leetcode.com/problems/number-of-enclaves/

class Solution:
    def BFS(self,grid,i,j,visited,rows,cols,ans=None):
        queue=[]
        queue.append((i,j))
        visited[i][j]=True
        direc=[[0,-1],[-1,0],[0,1],[1,0]]
        while(queue):
            x,y=queue.pop(0)
            if(ans):
                ans[0]+=1
            for d in direc:
                tempx=x+d[0]
                tempy=y+d[1]
                if(tempx>=0 and tempx<rows and tempy>=0 and tempy<cols and not visited[tempx][tempy] and grid[tempx][tempy]==1):
                    queue.append((tempx,tempy))
                    visited[tempx][tempy]=True
    def numEnclaves(self, grid: list[list[int]]) -> int:
        rows=len(grid)
        cols=len(grid[0])
        visited=[[False]*cols for _ in range(rows)]
        ans=[0]
        for i in range(0,cols):
            if(not visited[0][i] and grid[0][i]==1):
                self.BFS(grid,0,i,visited,rows,cols)
            if(not visited[rows-1][i] and grid[rows-1][i]==1):
                self.BFS(grid,rows-1,i,visited,rows,cols)
        for i in range(0,rows):
            if(not visited[i][0] and grid[i][0]==1):
                self.BFS(grid,i,0,visited,rows,cols)
            if(not visited[i][cols-1] and grid[i][cols-1]==1):
                self.BFS(grid,i,cols-1,visited,rows,cols)
        for i in range(1,rows-1):
            for j in range(1,cols-1):
                if(not visited[i][j] and grid[i][j]==1):
                    self.BFS(grid,i,j,visited,rows,cols,ans)
        return ans[0]
        
