# 700. Search in a Binary Search Tree
# https://leetcode.com/problems/search-in-a-binary-search-tree/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def solve(self,root:TreeNode,val:int):
        if(not root):
            return
        if(root.val==val):
            return root
        elif(val<root.val):
            return self.solve(root.left,val)
        else:
            return self.solve(root.right,val)            

    def searchBST(self, root: TreeNode | None, val: int) -> TreeNode | None:
        if(not root):
            return None
        return self.solve(root,val)   
        
