# 102. Binary Tree Level Order Traversal
# https://leetcode.com/problems/binary-tree-level-order-traversal/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        if(not root):
            return []
        q=[]
        q.append(root)
        ans=[]
        while(q):
            size=len(q)
            temp=[]
            for i in range(0,size):
                node=q.pop(0)
                temp.append(node.val)
                if(node.left):
                    q.append(node.left)
                if(node.right):
                    q.append(node.right)
            ans.append(temp)
        return ans                



        
