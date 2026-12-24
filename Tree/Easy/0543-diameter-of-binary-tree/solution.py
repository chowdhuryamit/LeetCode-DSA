# 543. Diameter of Binary Tree
# https://leetcode.com/problems/diameter-of-binary-tree/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    maxD=0
    def solve(self,root:TreeNode)->int:
        if(not root):
            return 0
        left=self.solve(root.left)
        right=self.solve(root.right)
        self.maxD=max(left+right,self.maxD)
        return max(left,right)+1    
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        if(not root):
            return 0
        self.solve(root)  
        return self.maxD
        
