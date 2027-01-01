# 200. Number of Islands
# https://leetcode.com/problems/number-of-islands/

class Solution:
    def BFS(self,grid,i,j,visited,rows,cols):
        queue=[]
        queue.append((i,j))
        visited[i][j]=True
        direc=[[0,-1],[-1,0],[0,1],[1,0]]
        while(queue):
            x,y=queue.pop(0)
            for d in direc:
                tempx=x+d[0]
                tempy=y+d[1]
                if(tempx>=0 and tempx<rows and tempy>=0 and tempy<cols and not visited[tempx][tempy] and grid[tempx][tempy]=="1"):
                    queue.append((tempx,tempy))
                    visited[tempx][tempy]=True

    def numIslands(self, grid: List[List[str]]) -> int:
        rows=len(grid)
        cols=len(grid[0])
        visited=[[False]*cols for _ in range(rows)]
        ans=0
        for i in range(0,rows):
            for j in range(0,cols):
                if(not visited[i][j] and grid[i][j]=="1"):
                    self.BFS(grid,i,j,visited,rows,cols)
                    ans+=1
        return ans

        
