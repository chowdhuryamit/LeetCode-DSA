# 145. Binary Tree Postorder Traversal
# https://leetcode.com/problems/binary-tree-postorder-traversal/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def solve(self,root:TreeNode,preorder:list,postorder:list,inorder:list)->None:
        if(not root):
            return
        preorder.append(root.val)
        self.solve(root.left,preorder,postorder,inorder)
        inorder.append(root.val)
        self.solve(root.right,preorder,postorder,inorder)
        postorder.append(root.val)    
    def postorderTraversal(self, root: TreeNode | None) -> list[int]:
        preorder,postorder,inorder=[],[],[]
        self.solve(root,preorder,postorder,inorder)
        print(preorder)
        print(postorder)
        print(inorder)
        return postorder
        
