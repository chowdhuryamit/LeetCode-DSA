# 109. Convert Sorted List to Binary Search Tree
# https://leetcode.com/problems/convert-sorted-list-to-binary-search-tree/

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def BST(self,flattenList,left,right):
        if(left>right):
            return None
        midValue = left+int((right-left)/2)  
        node=TreeNode(flattenList[midValue]) 
        node.left=self.BST(flattenList,left,midValue-1)
        node.right=self.BST(flattenList,midValue+1,right)
        return node
    def sortedListToBST(self, head: ListNode | None) -> TreeNode | None:
        if(not head):
            return head
        flattenList=[]
        temp=head
        while(temp):
            flattenList.append(temp.val)
            temp=temp.next
        return self.BST(flattenList,0,len(flattenList)-1)    

