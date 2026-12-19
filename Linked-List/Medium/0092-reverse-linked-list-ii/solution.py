# 92. Reverse Linked List II
# https://leetcode.com/problems/reverse-linked-list-ii/

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: ListNode | None, left: int, right: int) -> ListNode | None:
        if(not head or not head.next):
            return head    
        stack=[]
        temp=head
        length=1
        modifiedList=ListNode(-1)
        temp1=modifiedList
        while(temp):
            if(length>=left and length<=right):
                stack.append(temp)
                curr=temp
                temp=temp.next
                curr.next=None
                length+=1
            else:
                while(stack):
                    temp1.next=stack[-1]
                    stack.pop()
                    temp1=temp1.next
                temp1.next=temp
                temp1=temp1.next
                temp=temp.next
                length+=1
        while(stack):
            temp1.next=stack[-1]
            print(stack[-1].val)
            stack.pop()
            temp1=temp1.next 
        return modifiedList.next        


        
