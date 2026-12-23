# 82. Remove Duplicates from Sorted List II
# https://leetcode.com/problems/remove-duplicates-from-sorted-list-ii/

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        if(not head):
            return head
        newNode=ListNode(-1001)
        prev=newNode
        newTemp,temp=newNode,head
        while(temp):
            if(temp.next and temp.val==temp.next.val):
                prev=temp
                temp=temp.next
            elif(prev and temp.val==prev.val):
                prev=temp
                temp=temp.next
            else:
                newTemp.next=temp
                newTemp=newTemp.next
                temp=temp.next
                newTemp.next=None
                prev=newTemp
        return newNode.next                    
        
