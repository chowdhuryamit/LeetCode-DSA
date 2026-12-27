# 863. All Nodes Distance K in Binary Tree
# https://leetcode.com/problems/all-nodes-distance-k-in-binary-tree/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def buildGRP(self,root,grp):
        if(not root):
            return
        if(root.left):
           grp.setdefault(root,[]).append(root.left)
           grp.setdefault(root.left,[]).append(root)
           self.buildGRP(root.left,grp)
        if(root.right):
           grp.setdefault(root,[]).append(root.right)
           grp.setdefault(root.right,[]).append(root)
           self.buildGRP(root.right,grp)   

    def distanceK(self, root: TreeNode, target: TreeNode, k: int) -> List[int]:
        if(not root):
            return []
        if(k==0):
            return [target.val]
        grp={}
        self.buildGRP(root,grp)
        visited={}
        queue=[]
        ans=[]
        queue.append((target,0))
        visited[target]=True
        while(queue):
            node,dist=queue.pop(0)
            if(dist==k):
                ans.append(node.val)
            for n in grp.get(node,[]):
                if(not visited.get(n)):
                    queue.append((n,dist+1))
                    visited[n]=True
        return ans            


        
