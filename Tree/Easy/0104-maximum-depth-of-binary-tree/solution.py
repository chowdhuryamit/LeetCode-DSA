# 104. Maximum Depth of Binary Tree
# https://leetcode.com/problems/maximum-depth-of-binary-tree/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def solve(self, root)->int:
        if(not root):
            return 0
        left=self.solve(root.left)
        right=self.solve(root.right)
        return max(left,right)+1   
    def maxDepth(self, root: TreeNode | None) -> int:
        if(not root):
            return 0
        return self.solve(root)
        
