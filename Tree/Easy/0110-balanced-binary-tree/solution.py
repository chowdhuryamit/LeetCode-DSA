# 110. Balanced Binary Tree
# https://leetcode.com/problems/balanced-binary-tree/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def solve(self,root:TreeNode,isBalance:list[bool])->bool:
        if(not root):
            return 0
        left=self.solve(root.left,isBalance)
        right=self.solve(root.right,isBalance)
        if(abs(left-right)>1):
            isBalance[0]=False   
        return max(left,right)+1 
    def isBalanced(self, root: TreeNode | None) -> bool:
        isBalance=[True]
        self.solve(root,isBalance)
        return isBalance[0]
        
