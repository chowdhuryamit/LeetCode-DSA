# 215. Kth Largest Element in an Array
# https://leetcode.com/problems/kth-largest-element-in-an-array/

import heapq
class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        pq=[]
        idx=0
        while(k):
            heapq.heappush(pq, nums[idx])
            idx+=1
            k-=1
        for i in range(idx,len(nums)):
            num=nums[i]
            top=pq[0]
            if(top<num):
                heapq.heappop(pq)
                heapq.heappush(pq,num)
        return pq[0]
        
