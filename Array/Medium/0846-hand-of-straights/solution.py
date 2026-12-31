# 846. Hand of Straights
# https://leetcode.com/problems/hand-of-straights/

import heapq


class Solution:
    def isNStraightHand(self, hand: list[int], groupSize: int) -> bool:
        minimumRequired=groupSize*groupSize
        if len(hand)%groupSize != 0:
            return False
        else:
            m = {}
            for i in range(0, len(hand)):
                if m.get(hand[i]):
                    m[hand[i]] = m[hand[i]] + 1
                else:
                    m[hand[i]] = 1
            pq = []
            for key in m:
                heapq.heappush(pq, (key, m[key]))
            tempList = []
            print(pq)
            while pq:
                lastEle = -1
                for i in range(0, groupSize):
                    if(len(pq)==0):
                        return False
                    ele, freq = heapq.heappop(pq)
                    if lastEle == -1:
                        lastEle = ele
                        freq -= 1
                        if freq:
                            tempList.append((ele, freq))
                    elif ele - lastEle != 1:
                        return False
                    else:
                        lastEle = ele
                        freq -= 1
                        if freq:
                            tempList.append((ele, freq))
                while(tempList):
                    ele,freq=tempList.pop()
                    heapq.heappush(pq,(ele,freq))
            return True

