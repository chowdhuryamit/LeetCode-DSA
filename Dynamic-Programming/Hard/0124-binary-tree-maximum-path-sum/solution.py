# 124. Binary Tree Maximum Path Sum
# https://leetcode.com/problems/binary-tree-maximum-path-sum/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    maxP=-float("inf")
    def solve(self,root:TreeNode)->None:
        if(not root):
            return 0
        left=max(0,self.solve(root.left))
        right=max(0,self.solve(root.right))
        self.maxP=max(self.maxP,left+right+root.val)
        return max(left,right)+root.val  
    def maxPathSum(self, root: TreeNode | None) -> int:
        if(not root):
            return 0
        self.solve(root)
        return self.maxP   
        
