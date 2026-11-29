# 1290. Convert Binary Number in a Linked List to Integer
# https://leetcode.com/problems/convert-binary-number-in-a-linked-list-to-integer/

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def getLength(self,head):
        temp=head
        count=0
        while(temp):
            temp=temp.next
            count+=1
        return count
    def getDecimalValue(self, head: ListNode | None) -> int:
        if head is None:
            return 0
        else:
            length=self.getLength(head)
            length-=1
            temp=head
            ans=0
            while(temp):
                ans+=temp.val*(2**length)
                temp=temp.next
                length-=1
            return ans



        
