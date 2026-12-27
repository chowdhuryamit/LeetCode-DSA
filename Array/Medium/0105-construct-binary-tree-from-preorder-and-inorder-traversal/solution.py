# 105. Construct Binary Tree from Preorder and Inorder Traversal
# https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    index=0
    def solve(self,preorder,mapInorder,left,right):
        if(left>right):
            return None
        Node=TreeNode(preorder[self.index])
        self.index+=1
        Node.left=self.solve(preorder,mapInorder,left,mapInorder[Node.val]-1)
        Node.right=self.solve(preorder,mapInorder,mapInorder[Node.val]+1,right)
        return Node    
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        mapInorder={}
        for i in range(0,len(inorder)):
            mapInorder[inorder[i]]=i
        return self.solve(preorder,mapInorder,0,len(preorder)-1)
        
