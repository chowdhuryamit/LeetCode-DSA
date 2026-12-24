# 144. Binary Tree Preorder Traversal
# https://leetcode.com/problems/binary-tree-preorder-traversal/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def solve(self,root:TreeNode,ans:list)->None:
        if(not root):
            return
        ans.append(root.val)
        self.solve(root.left,ans)
        self.solve(root.right,ans)    
    def preorderTraversal(self, root: TreeNode | None) -> list[int]:
        ans=[]
        self.solve(root,ans)
        return ans
        
