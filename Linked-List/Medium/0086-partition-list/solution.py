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
            lowerValueNodes=ListNode(-1)
            higherValueNodes=ListNode(-1)
            temp=head
            temp1=lowerValueNodes
            temp2=higherValueNodes
            while(temp):
                if(temp.val<x):
                    temp1.next=temp
                    temp1=temp1.next
                    temp=temp.next
                    temp1.next=None
                else:
                    temp2.next=temp
                    temp2=temp2.next
                    temp=temp.next
                    temp2.next=None
            temp1.next=higherValueNodes.next
            return lowerValueNodes.next     







        
