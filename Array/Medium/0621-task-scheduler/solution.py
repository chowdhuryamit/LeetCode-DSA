# 621. Task Scheduler
# https://leetcode.com/problems/task-scheduler/

import heapq
class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        m={}
        for item in tasks:
            if(m.get(item)):
                m[item]=m[item]+1
            else:
                m[item]=1
        pq=[]
        for key in m:
            heapq.heappush(pq,-m[key])
        pqW=[]
        time=0
        while(len(pq)!=0 or len(pqW)!=0):
            time+=1
            if(pq):
                ele=heapq.heappop(pq)
                if(ele+1<0):
                    heapq.heappush(pqW,(n+time,ele+1))
            while(pqW):
                t,e=pqW[0]
                if(t<=time):
                    heapq.heappop(pqW)
                    heapq.heappush(pq,e)
                else:
                    break
        return time

        
