# 662. Maximum Width of Binary Tree
# https://leetcode.com/problems/maximum-width-of-binary-tree/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def widthOfBinaryTree(self, root: TreeNode | None) -> int:
        if(not root):
            return 0
        queue=[]
        queue.append((root,0))
        ans=0
        while(queue):
            size=len(queue)
            n1,id1=queue[0]
            n2,id2=queue[-1]
            ans=max(ans,id2-id1+1)
            for i in range(0,size):
                node,index=queue.pop(0)
                if(node.left):
                    queue.append((node.left,index*2))
                if(node.right):
                    queue.append((node.right,index*2+1))
        return ans    

        
