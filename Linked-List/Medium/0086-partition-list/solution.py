# 86. Partition List
# https://leetcode.com/problems/partition-list/

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def partition(self, head: ListNode | None, x: int) -> ListNode | None:
        if(not head or not head.next):
            return head
        else:
            newHead=ListNode(-1)
            temp1=newHead
            temp2=head
            while(temp2):
                if(temp2.val<x):
                    temp1.next=ListNode(temp2.val)
                    temp1=temp1.next
                temp2=temp2.next
            temp2=head
            while(temp2):
                if(temp2.val>=x):
                    temp1.next=ListNode(temp2.val)
                    temp1=temp1.next
                temp2=temp2.next
            return newHead.next    




        
