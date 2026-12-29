# 235. Lowest Common Ancestor of a Binary Search Tree
# https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/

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
        leftAns=self.solve(root.left,p,q)
        rightAns=self.solve(root.right,p,q)
        if(leftAns and rightAns):
            return root
        elif(leftAns):
            return leftAns
        elif(rightAns):
            return rightAns
        else:
            return None           
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        if(not root):
            return None
        return self.solve(root,p,q)    
        
