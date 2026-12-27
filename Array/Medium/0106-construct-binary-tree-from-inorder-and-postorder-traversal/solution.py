# 106. Construct Binary Tree from Inorder and Postorder Traversal
# https://leetcode.com/problems/construct-binary-tree-from-inorder-and-postorder-traversal/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    index = 0

    def solve(self, postorder, mapInorder, left, right):
        if left > right or self.index<0:
            return None
        Node = TreeNode(postorder[self.index])
        self.index -= 1
        Node.right = self.solve(postorder, mapInorder, mapInorder[Node.val] + 1, right)
        Node.left = self.solve(postorder, mapInorder, left, mapInorder[Node.val] - 1)
        
        return Node

    def buildTree(self, inorder: list[int], postorder: list[int]) -> TreeNode | None:
        mapInorder = {}
        self.index=len(postorder)-1
        for i in range(0, len(inorder)):
            mapInorder[inorder[i]] = i
        return self.solve(postorder, mapInorder, 0, len(postorder) - 1)

