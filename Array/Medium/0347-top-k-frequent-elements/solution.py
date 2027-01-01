# 347. Top K Frequent Elements
# https://leetcode.com/problems/top-k-frequent-elements/

import heapq
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        dic={}
        for num in nums:
            if(dic.get(num)):
                dic[num]=dic[num]+1
            else:
                dic[num]=1
        minHeap=[]
        count=0
        for key in list(dic.keys()):
            if(count>=k):
                break
            heapq.heappush(minHeap,(dic[key],key))
            count+=1
            del dic[key]
        for key in dic:
            freq,num=minHeap[0]
            if(dic[key]>freq):
                heapq.heappop(minHeap)
                heapq.heappush(minHeap,(dic[key],key))
        ans=[]
        while(minHeap):
            freq,num=heapq.heappop(minHeap)
            ans.append(num)
        return ans




        
