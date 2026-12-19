# 114. Flatten Binary Tree to Linked List
# https://leetcode.com/problems/flatten-binary-tree-to-linked-list/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    prev=None
    def BuildLinkedList(self,root):
        if(not root):
            return None
        self.BuildLinkedList(root.right)
        self.BuildLinkedList(root.left)
        root.right=self.prev
        root.left=None
        self.prev=root  
    def flatten(self, root: TreeNode | None) -> None:
        if(not root):
            return root
        self.BuildLinkedList(root)    
        
