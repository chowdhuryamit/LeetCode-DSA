# 543. Diameter of Binary Tree
# https://leetcode.com/problems/diameter-of-binary-tree/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def solve(self,root:TreeNode,maxD:list[int])->int:
        if(not root):
            return 0
        left=self.solve(root.left,maxD)
        right=self.solve(root.right,maxD)
        maxD[0]=max(left+right,maxD[0])
        return max(left,right)+1    
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        if(not root):
            return 0
        maxD=[0]    
        self.solve(root,maxD)  
        return maxD[0] 
        
