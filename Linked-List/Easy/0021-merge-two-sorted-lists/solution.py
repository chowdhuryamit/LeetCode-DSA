# 21. Merge Two Sorted Lists
# https://leetcode.com/problems/merge-two-sorted-lists/

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        temp1=list1
        temp2=list2
        newHead=ListNode(-1)
        newTemp=newHead
        while(temp1 and temp2):
            if(temp1.val<temp2.val):
                newTemp.next=temp1
                temp1=temp1.next
                newTemp=newTemp.next
                newTemp.next=None
            else:
                newTemp.next=temp2
                temp2=temp2.next
                newTemp=newTemp.next
                newTemp.next=None
        while(temp1):
            newTemp.next=temp1
            break
        while(temp2):
            newTemp.next=temp2
            break
        return newHead.next    



        
