# 295. Find Median from Data Stream
# https://leetcode.com/problems/find-median-from-data-stream/

import heapq
class MedianFinder:

    def __init__(self):
        self.minHeap=[]
        self.maxHeap=[]
        self.median=0

    def addNum(self, num: int) -> None:
        if(len(self.minHeap)==len(self.maxHeap)):
            if(num>self.median):
                heapq.heappush(self.minHeap,num)
                self.median=self.minHeap[0]
            else:
                heapq.heappush_max(self.maxHeap,num)
                self.median=self.maxHeap[0]
        elif(len(self.maxHeap)>len(self.minHeap)):
            if(num>self.median):
                heapq.heappush(self.minHeap,num)
            else:
                heapq.heappush(self.minHeap,heapq.heappop_max(self.maxHeap))
                heapq.heappush_max(self.maxHeap,num)
            self.median=(self.minHeap[0]+self.maxHeap[0])/2
        else:
            if(num<self.median):
                heapq.heappush_max(self.maxHeap,num)
            else:
                heapq.heappush_max(self.maxHeap,heapq.heappop(self.minHeap))
                heapq.heappush(self.minHeap,num)
            self.median=(self.minHeap[0]+self.maxHeap[0])/2

    def findMedian(self) -> float:
        return self.median
        


# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()
