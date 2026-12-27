# 222. Count Complete Tree Nodes
# https://leetcode.com/problems/count-complete-tree-nodes/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def getLeftHeight(self,root):
        if(not root):
            return 0
        return 1+self.getLeftHeight(root.left)
    def getRightHeight(self,root):
        if(not root):
            return 0
        return 1+self.getRightHeight(root.right)            
    def countNodes(self, root: TreeNode | None) -> int:
        if(not root):
            return 0
        leftHeight=self.getLeftHeight(root.left)
        rightHeight=self.getRightHeight(root.right) 
        if(leftHeight==rightHeight):
            return (2**(leftHeight+1))-1
        else:
            l=self.countNodes(root.left)
            r=self.countNodes(root.right)
            return l+r+1

        
