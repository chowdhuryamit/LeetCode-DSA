# 23. Merge k Sorted Lists
# https://leetcode.com/problems/merge-k-sorted-lists/

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
import heapq
class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        newHead=ListNode(-1)
        temp=newHead
        pq=[]
        idx=0
        for node in lists:
            if(node):
                heapq.heappush(pq,(node.val,idx,node))
                idx+=1
        while(pq):
            val,idx,node=heapq.heappop(pq)
            temp.next=node
            temp=temp.next
            if(node.next):
                heapq.heappush(pq,(node.next.val,idx,node.next))
                idx+=1
            temp.next=None
        return newHead.next
        
