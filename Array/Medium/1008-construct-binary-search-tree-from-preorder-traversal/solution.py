# 1008. Construct Binary Search Tree from Preorder Traversal
# https://leetcode.com/problems/construct-binary-search-tree-from-preorder-traversal/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def solve(self,root,val):
        if(not root):
            return TreeNode(val)
        if(root.val<val):
            root.right=self.solve(root.right,val)
        else:
            root.left=self.solve(root.left,val)   
        return root         
    def bstFromPreorder(self, preorder: list[int]) -> TreeNode | None:
        root=TreeNode(preorder[0])
        for i in range(1,len(preorder)):
            self.solve(root,preorder[i])
        return root
        
