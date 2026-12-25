# 103. Binary Tree Zigzag Level Order Traversal
# https://leetcode.com/problems/binary-tree-zigzag-level-order-traversal/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def zigzagLevelOrder(self, root: TreeNode | None) -> list[list[int]]:
        if(not root):
            return []
        queue=[]
        queue.append(root)
        ans=[]
        turn=0
        while(queue):
            size=len(queue)
            temp=[]
            for i in range(0,size):
                ele=queue.pop(0)
                temp.append(ele.val)
                if(ele.left):
                    queue.append(ele.left)
                if(ele.right):
                    queue.append(ele.right)
            if(turn%2==0):
                ans.append(temp)
                turn+=1
            else:
                temp.reverse()
                ans.append(temp)
                turn+=1   
        return ans                 


        
