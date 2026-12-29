# 98. Validate Binary Search Tree
# https://leetcode.com/problems/validate-binary-search-tree/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def solve(self,root,maxi,mini):
        if(not root):
            return True
        leftAns=self.solve(root.left,root.val,mini)
        rightAns=self.solve(root.right,maxi,root.val)
        if(leftAns and rightAns):
            if(root.val<maxi and root.val>mini):
                return True
            else:
                return False
        else:
            return False                
    def isValidBST(self, root: TreeNode | None) -> bool:
        maxi=float('inf')
        mini=float('-inf')
        return self.solve(root,maxi,mini)

