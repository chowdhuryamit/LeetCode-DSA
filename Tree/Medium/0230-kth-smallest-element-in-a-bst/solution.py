# 230. Kth Smallest Element in a BST
# https://leetcode.com/problems/kth-smallest-element-in-a-bst/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def solve(self,root,ans):
        if(not root or ans[0]!=-1):
            return
        self.solve(root.left,ans)    
        if(ans[1]>0):
            ans[1]-=1
            if(ans[1]==0):
                ans[0]=root.val
        self.solve(root.right,ans)    
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        ans=[-1,k]
        self.solve(root,ans)
        return ans[0]
        
