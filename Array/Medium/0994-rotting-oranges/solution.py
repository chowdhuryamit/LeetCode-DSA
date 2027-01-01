# 994. Rotting Oranges
# https://leetcode.com/problems/rotting-oranges/

class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        rows=len(grid)
        cols=len(grid[0])
        queue=[]
        direction=[[0,-1],[-1,0],[0,1],[1,0]]
        for i in range(0,rows):
            for j in range(0,cols):
                if(grid[i][j]==2):
                    queue.append((i,j))
                    grid[i][j]=0
        time=0
        while(queue):
            size=len(queue)
            for i in range(0,size):
                row,col=queue.pop(0)
                for d in direction:
                    x=row+d[0]
                    y=col+d[1]
                    if(x>=0 and x<rows and y>=0 and y<cols and grid[x][y]==1):
                        queue.append((x,y))
                        grid[x][y]=0
            if(queue):
                time+=1
        for i in range(0,rows):
            for j in range(0,cols):
                if(grid[i][j]==1):
                    return -1
        return time


        
