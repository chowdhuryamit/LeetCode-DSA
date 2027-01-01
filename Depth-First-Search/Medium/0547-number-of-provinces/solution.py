# 547. Number of Provinces
# https://leetcode.com/problems/number-of-provinces/

class Solution:
    def BFS(self,node,graph,visited):
        queue=[]
        queue.append(node)
        visited[node]=True
        while(queue):
            node=queue[0]
            queue.pop(0)
            for ngh in graph.get(node,[]):
                if(not visited.get(ngh)):
                    queue.append(ngh)
                    visited[ngh]=True
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        graph={}
        for i in range(0,len(isConnected)):
            for j in range (0,len(isConnected[i])):
                if(isConnected[i][j]==1):
                   u=i
                   v=j
                   graph.setdefault(i,[]).append(j)
                   graph.setdefault(j,[]).append(i)
        ans=0
        visited={}
        for i in range(0,len(isConnected)):
            if(not visited.get(i)):
                self.BFS(i,graph,visited)
                ans+=1
        return ans
        
