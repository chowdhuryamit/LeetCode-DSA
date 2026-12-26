# 236. Lowest Common Ancestor of a Binary Tree
# https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def solve(self,root,p,q):
        if(not root):
            return None
        if(root==p or root==q):
            return root
        left=self.solve(root.left,p,q)
        right=self.solve(root.right,p,q)
        if(left and right):
            return root
        elif(left):
            return left
        elif(right):
            return right
        else:
            return None                            

    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
       return self.solve(root,p,q)
        
