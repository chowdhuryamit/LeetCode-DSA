# 2685. Count the Number of Complete Components
# https://leetcode.com/problems/count-the-number-of-complete-components/

class Solution:
    def checkComplete(self,node,visited,graph):
        countNode=0
        countEdge=0
        queue=[]
        queue.append(node)
        visited[node]=True
        while(queue):
            node=queue.pop(0)
            countNode+=1
            neighbors=graph.get(node,[])
            countEdge+=len(neighbors)
            for ngh in neighbors:
                if(not visited.get(ngh)):
                    queue.append(ngh)
                    visited[ngh]=True
        countEdge=countEdge//2
        if((countNode*(countNode-1))//2==countEdge):
            return True
        else:
            return False

    def countCompleteComponents(self, n: int, edges: List[List[int]]) -> int:
        graph={}
        for edge in edges:
            u=edge[0]
            v=edge[1]
            graph.setdefault(u,[]).append(v)
            graph.setdefault(v,[]).append(u)
        visited={}
        ans=0
        for i in range(0,n):
            if(not visited.get(i)):
                if(self.checkComplete(i,visited,graph)):
                    ans+=1
        return ans
        
