"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

import heapq
class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:

        intervals.sort(key = lambda obj : obj.start)
        ends = []
        for m in intervals:
            if ends and ends[0] <= m.start:
                heapq.heappop(ends)
            heapq.heappush(ends, m.end)
        return len(ends)