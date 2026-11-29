# 876. Middle of the Linked List
# https://leetcode.com/problems/middle-of-the-linked-list/

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def getLength(self,head):
        count=0
        temp=head
        while(temp):
            count+=1
            temp=temp.next
        return count    
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        if(head==None):
            return None
        else:
            length=self.getLength(head)
            halfLength=int(length/2)
            temp=head
            while(halfLength):
                temp=temp.next
                halfLength-=1
            return temp    

        
