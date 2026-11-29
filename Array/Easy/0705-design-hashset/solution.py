# 705. Design HashSet
# https://leetcode.com/problems/design-hashset/

class Node:
    def __init__(self,val):
        self.val=val
        self.next=None

class MyHashSet:

    def __init__(self):
        self.head=None
        

    def add(self, key: int) -> None:
        if(self.head==None):
            self.head=Node(key)
        else:
            temp=self.head
            found=False
            while(temp):
                if(temp.val==key):
                    found=True
                    break
                if(temp.next==None):
                    break
                else:
                    temp=temp.next
            if(found):
                return
            else:
                temp.next=Node(key)                    
                
    def remove(self, key: int) -> None:
        if(self.head==None):
            return
        elif(self.head.next==None and self.head.val==key):
            self.head=None
        elif(self.head.next==None):
            return
        elif(self.head.val==key):
            self.head=self.head.next
            return    
        else:
            prev=self.head
            curr=self.head.next
            while(curr):
                if(curr.val==key):
                    prev.next=curr.next
                    curr.next=None
                    return
                else:
                    prev=curr
                    curr=curr.next

    def contains(self, key: int) -> bool:
        temp=self.head
        found=False
        while(temp):
            if(temp.val==key):
                found=True
                break
            else:
                temp=temp.next
        return found    

        


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)
