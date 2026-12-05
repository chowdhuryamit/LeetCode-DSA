# 19. Remove Nth Node From End of List
# https://leetcode.com/problems/remove-nth-node-from-end-of-list/

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def getLength(self,head):
        count,temp=0,head
        while(temp):
            count+=1
            temp=temp.next
        return count    
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        if(not head):
            return None
        else:
            length=self.getLength(head)
            posFromStart=length-n
            if(posFromStart==0):
                return head.next
            else:
                curr,prev=head,head
                while(posFromStart):
                    prev=curr
                    curr=curr.next
                    posFromStart-=1
                prev.next=curr.next
                curr.next=None
                return head    


        
