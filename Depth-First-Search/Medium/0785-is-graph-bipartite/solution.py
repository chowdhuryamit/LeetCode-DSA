# 785. Is Graph Bipartite?
# https://leetcode.com/problems/is-graph-bipartite/

class Solution:
    ans=True
    def DFS(self,node,visited,colorMap,color,graph):
        if(not self.ans):
            return
        for ngh in graph[node]:
            if(colorMap.get(ngh)==color):
                self.ans=False
                return
        colorMap[node]=color
        visited[node]=True
        for ngh in graph[node]:
            if(not visited.get(ngh)):
                self.DFS(ngh,visited,colorMap,not color,graph)


    def isBipartite(self, graph: list[list[int]]) -> bool:
        visited={}
        colorMap={}
        vertices=len(graph)
        for i in range(0,vertices):
            if(not visited.get(i)):
                self.DFS(i,visited,colorMap,True,graph)
        return self.ans


        
