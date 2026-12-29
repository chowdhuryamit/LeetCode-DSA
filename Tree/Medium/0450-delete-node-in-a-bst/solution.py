# 450. Delete Node in a BST
# https://leetcode.com/problems/delete-node-in-a-bst/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def solve(self,root,key):
        if(not root):
            return None
        if(root.val==key):
            if(not root.left and not root.right):
                return None
            elif(not root.right):
                temp=root.left
                root.left=None
                return temp
            elif(not root.left):
                temp=root.right
                root.right=None
                return temp    
            else:
                tempRoot=root.right
                tempLeft=tempRoot.left
                tempRoot.left=root.left
                temp=tempRoot.left
                while(temp.right):
                    temp=temp.right
                temp.right=tempLeft
                return tempRoot    
        elif(root.val>key):
            root.left=self.solve(root.left,key)
            return root
        else:
            root.right=self.solve(root.right,key)
            return root        
    def deleteNode(self, root: TreeNode | None, key: int) -> TreeNode | None:
        return self.solve(root,key)
        
