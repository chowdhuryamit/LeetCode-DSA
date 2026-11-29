# 3507. Minimum Pair Removal to Sort Array I
# https://leetcode.com/problems/minimum-pair-removal-to-sort-array-i/

class Node:
    def __init__(self,val):
        self.val=val
        self.next=None

class Solution:
    def notSorted(self,head):
        temp=head
        while(temp.next):
            if(temp.val>temp.next.val):
                return True
            else:
                temp=temp.next
        return False    

    def findMinSumPosition(self,head):
        minSum=float('inf')
        pos,count=0,0
        temp=head
        while(temp.next):
            if(temp.val+temp.next.val<minSum):
                minSum=temp.val+temp.next.val
                temp=temp.next
                pos=count
                count+=1
            else:
                temp=temp.next
                count+=1
        return pos        


    def minimumPairRemoval(self, nums: List[int]) -> int:
        if(len(nums)==1):
            return 0
        else:
            head=Node(nums[0])
            temp=head
            for i in range(1,len(nums)):
               temp.next=Node(nums[i])
               temp=temp.next
            operations=0
            while(self.notSorted(head)):
                operations+=1
                pos=self.findMinSumPosition(head)
                temp=head
                while(pos>0):
                    temp=temp.next
                    pos-=1
                temp.val=temp.val+temp.next.val
                temp.next=temp.next.next   
            return operations     





        
