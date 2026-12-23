import math
import heapq

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:

        h = []
        tiebreaker = 1
        res = []

        for point in points:
            distance = math.sqrt(point[0]**2 + point[1]**2)
            heapq.heappush(h, (distance, tiebreaker, point))
            tiebreaker += 1

        while k>0:
            res.append(heapq.heappop(h)[2])
            k -= 1

        return res