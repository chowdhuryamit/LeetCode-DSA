# 2385. Amount of Time for Binary Tree to Be Infected
# https://leetcode.com/problems/amount-of-time-for-binary-tree-to-be-infected/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildGraph(self,root,graph):
        if(not root):
            return
        if(root.left):
            graph.setdefault(root.val,[]).append(root.left.val)
            graph.setdefault(root.left.val,[]).append(root.val)
        if(root.right):
            graph.setdefault(root.val,[]).append(root.right.val)
            graph.setdefault(root.right.val,[]).append(root.val)
        self.buildGraph(root.left,graph)
        self.buildGraph(root.right,graph)    

    def amountOfTime(self, root: TreeNode | None, start: int) -> int:
        if(not root):
            return None
        time=0
        graph={}
        self.buildGraph(root,graph)
        queue=[start]
        visited={start:True}
        while(queue):
           time+=1
           size=len(queue)
           for i in range(0,size):
                node=queue.pop(0)
                for item in graph.get(node,[]):
                    if(not visited.get(item)):
                        visited[item]=True
                        queue.append(item)
        return time-1                


        
