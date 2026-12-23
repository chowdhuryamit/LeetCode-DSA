# 148. Sort List
# https://leetcode.com/problems/sort-list/

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def getMid(self, head):
        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return slow

    def merge(self, left, right):
        t1, t2 = left, right
        temp = ListNode(-1)
        head = temp
        while t1 and t2:
            if t1.val < t2.val:
                temp.next = t1
                t1 = t1.next
            else:
                temp.next = t2
                t2 = t2.next
            temp = temp.next
        temp.next = t1 if t1 else t2
        return head.next

    def sortList(self, head: ListNode | None) -> ListNode | None:
        if not head or not head.next:
            return head
        mid = self.getMid(head)
        right_head = mid.next
        mid.next = None
        left = self.sortList(head)
        right = self.sortList(right_head)
        return self.merge(left, right)

