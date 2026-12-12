# 61. Rotate List
# https://leetcode.com/problems/rotate-list/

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
            count+=1
            temp=temp.next
        return count

    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:
        if(not head):
            return None
        length=self.getLength(head)
        intactList=length-k if k<=length else length-(k%length)
        if(intactList==0 or intactList ==length):
            return head
        else:
            intactList-=1
            curr=head    
            while(intactList):
                intactList-=1
                curr=curr.next
            lastNode=curr.next
            newHead=lastNode
            while(lastNode.next):
                lastNode=lastNode.next
            curr.next=None
            lastNode.next=head
            return newHead        
        
