"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""
from collections import deque


class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        h = []
        intervals = sorted(intervals, key=lambda x: (x.start, x.end))
        ans = 0
        for interval in intervals:
            while len(h) > 0 and h[0] <= interval.start:
                heapq.heappop(h)
            
            heapq.heappush(h,interval.end)
            if len(h) > ans:
                ans = len(h)
        return ans