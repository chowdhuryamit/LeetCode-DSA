# 145. Binary Tree Postorder Traversal
# https://leetcode.com/problems/binary-tree-postorder-traversal/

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
        self.solve(root.left,ans)
        self.solve(root.right,ans)
        ans.append(root.val)    
    def postorderTraversal(self, root: TreeNode | None) -> list[int]:
        ans=[]
        self.solve(root,ans)
        return ans
        
