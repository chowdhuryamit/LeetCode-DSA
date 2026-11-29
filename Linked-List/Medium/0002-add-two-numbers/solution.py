# 2. Add Two Numbers
# https://leetcode.com/problems/add-two-numbers/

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
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        lengthL1=self.getLength(l1)
        lengthL2=self.getLength(l2)
        temp1,temp2,carry=l1,l2,0
        if(lengthL1>lengthL2):
            prev=None
            while(temp1 and temp2):
                total=temp1.val+temp2.val+carry
                temp1.val=total%10
                total//=10
                carry=total
                prev=temp1
                temp1=temp1.next
                temp2=temp2.next
            while(temp1):
                total=temp1.val+carry
                temp1.val=total%10
                total//=10
                carry=total
                prev=temp1
                temp1=temp1.next
            if(carry):
                prev.next=ListNode(carry)    
            return l1
        else:
            prev=None
            while(temp1 and temp2):
                total=temp1.val+temp2.val+carry
                temp2.val=total%10
                total//=10
                carry=total
                prev=temp2
                temp1=temp1.next
                temp2=temp2.next
            while(temp2):
                total=temp2.val+carry
                temp2.val=total%10
                total//=10
                carry=total
                prev=temp2
                temp2=temp2.next
            if(carry):
                prev.next=ListNode(carry)
            return l2




        
