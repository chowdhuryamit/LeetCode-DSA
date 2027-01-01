# 542. 01 Matrix
# https://leetcode.com/problems/01-matrix/

class Solution:
    def updateMatrix(self, mat: list[list[int]]) -> list[list[int]]:
        rows=len(mat)
        cols=len(mat[0])
        queue=[]
        direction=[[0,-1],[-1,0],[0,1],[1,0]]
        visited=[[False]*cols for _ in range (rows)]
        for i in range(0,rows):
            for j in range(0,cols):
                if(mat[i][j]==0):
                    queue.append((i,j))
                    visited[i][j]=True
        level=0
        while(queue):
            size=len(queue)
            for i in range(0,size):
                row,col=queue.pop(0)
                mat[row][col]=level
                for d in direction:
                    x=row+d[0]
                    y=col+d[1]
                    if(x>=0 and x<rows and y>=0 and y<cols and mat[x][y]==1 and not visited[x][y]):
                        queue.append((x,y))
                        visited[x][y]=True
            level+=1
        return mat
        
