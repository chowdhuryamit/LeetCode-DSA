# 100. Same Tree
# https://leetcode.com/problems/same-tree/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def solve(self,p,q)->bool:
        if(p and q):
            if(p.val==q.val):
                left=self.solve(p.left,q.left)
                right=self.solve(p.right,q.right)
                return left and right
            else:
                return False
        if(not p and not q):
            return True
        else:
            return False               

    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        return self.solve(p,q)
        
