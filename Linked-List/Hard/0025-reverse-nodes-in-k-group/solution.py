# 25. Reverse Nodes in k-Group
# https://leetcode.com/problems/reverse-nodes-in-k-group/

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
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        if(not head or not head.next):
            return head
        length=self.getLength(head)  
        temp=head
        newHead=ListNode(-1)
        newTemp=newHead
        stack=[]
        while(length>=k):
            for i in range(0,k):
                stack.append(temp)
                temp=temp.next
            while(stack):
                newTemp.next=stack.pop()
                newTemp=newTemp.next
            length-=k
        newTemp.next=temp
        return newHead.next            

        
