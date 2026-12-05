# 24. Swap Nodes in Pairs
# https://leetcode.com/problems/swap-nodes-in-pairs/

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def solve(self,head):
        if(not head):
            return None
        if(not head.next):
            return head
        nextNode=head.next
        head.next=self.solve(nextNode.next)
        nextNode.next=head
        return nextNode        
    def swapPairs(self, head: ListNode | None) -> ListNode | None:
        return self.solve(head)
        
