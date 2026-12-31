# 703. Kth Largest Element in a Stream
# https://leetcode.com/problems/kth-largest-element-in-a-stream/

import heapq
class KthLargest:

    def __init__(self, k: int, nums: list[int]):
        self.pq=[]
        self.k=k
        for num in nums:
            heapq.heappush(self.pq,num)
    
    def add(self, val: int) -> int:
        heapq.heappush(self.pq,val)
        while(len(self.pq)>self.k):
            heapq.heappop(self.pq)
        return self.pq[0]

        


# Your KthLargest object will be instantiated and called as such:
# obj = KthLargest(k, nums)
# param_1 = obj.add(val)
