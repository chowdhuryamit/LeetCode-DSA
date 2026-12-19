# 116. Populating Next Right Pointers in Each Node
# https://leetcode.com/problems/populating-next-right-pointers-in-each-node/

"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, left: 'Node' = None, right: 'Node' = None, next: 'Node' = None):
        self.val = val
        self.left = left
        self.right = right
        self.next = next
"""

class Solution:
    def connect(self, root: 'Optional[Node]') -> 'Optional[Node]':
        if(not root):
            return root
        q=deque([root])
        while(q):
            size=len(q)
            for i in range(0,size):
                ele=q.popleft()
                if(i==size-1):
                    if(ele.left):
                        q.append(ele.left)
                    if(ele.right):
                        q.append(ele.right)
                else:
                    ele.next=q[0]
                    if(ele.left):
                        q.append(ele.left)
                    if(ele.right):
                        q.append(ele.right)
        return root

        
