# 706. Design HashMap
# https://leetcode.com/problems/design-hashmap/

class Node:
    def __init__(self,key,val):
        self.key=key
        self.val=val
        self.next=None
class MyHashMap:

    def __init__(self):
        self.head=None
        
    def put(self, key: int, value: int) -> None:
        if(self.head==None):
            self.head=Node(key,value)
        else:
            temp=self.head
            found=False
            while(temp):
                if(temp.key==key):
                    temp.val=value
                    found=True
                    break
                if(temp.next==None):
                    break
                else:
                    temp=temp.next
            if(found):
                return
            else:
                temp.next=Node(key,value) 
        
    def get(self, key: int) -> int:
        temp=self.head
        found=-1
        while(temp):
            if(temp.key==key):
                found=temp.val
                break
            else:
                temp=temp.next
        return found    
        
    def remove(self, key: int) -> None:
        if(self.head==None):
            return
        elif(self.head.next==None and self.head.key==key):
            self.head=None
        elif(self.head.next==None):
            return
        elif(self.head.key==key):
            self.head=self.head.next
            return    
        else:
            prev=self.head
            curr=self.head.next
            while(curr):
                if(curr.key==key):
                    prev.next=curr.next
                    curr.next=None
                    return
                else:
                    prev=curr
                    curr=curr.next
        


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)
