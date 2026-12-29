# 701. Insert into a Binary Search Tree
# https://leetcode.com/problems/insert-into-a-binary-search-tree/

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
        elif(root.val<val):
            root.right = self.solve(root.right,val)
            return root
        else:
            root.left = self.solve(root.left,val)
            return root        
    def insertIntoBST(self, root: TreeNode | None, val: int) -> TreeNode | None:
        return self.solve(root,val)
        
