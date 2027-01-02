# 207. Course Schedule
# https://leetcode.com/problems/course-schedule/

class Solution:
    ans=True
    def DFS(self,node,graph,visited,currentPath):
        if(not self.ans):
            return
        for ngh in graph.get(node,[]):
            if(not visited.get(ngh)):
                visited[ngh]=True
                currentPath[ngh]=True
                self.DFS(ngh,graph,visited,currentPath)
                del currentPath[ngh]
            elif(visited.get(ngh) and currentPath.get(ngh)):
                self.ans=False
                return

    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        graph={}
        for edge in prerequisites:
            u=edge[0]
            v=edge[1]
            graph.setdefault(u,[]).append(v)
        visited={}
        currentPath={}
        for i in range(0,numCourses):
            if(not visited.get(i)):
                visited[i]=True
                currentPath[i]=True
                self.DFS(i,graph,visited,currentPath)
                del currentPath[i]
        return self.ans
        
