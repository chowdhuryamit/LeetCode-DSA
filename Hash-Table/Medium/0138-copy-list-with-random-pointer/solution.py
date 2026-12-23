# 138. Copy List with Random Pointer
# https://leetcode.com/problems/copy-list-with-random-pointer/

"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        OldNewMap={}
        temp=head
        while(temp):
            newNode=Node(temp.val)
            OldNewMap[temp]=newNode
            temp=temp.next
        temp=head
        NewHead=None
        count=1
        while(temp):
            node=OldNewMap.get(temp)
            if(count==1):
                NewHead=node
                count+=1
            node.next=OldNewMap.get(temp.next)
            node.random=OldNewMap.get(temp.random)
            temp=temp.next
        return NewHead

        
