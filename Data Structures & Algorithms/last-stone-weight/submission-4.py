import heapq
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:

        h = [-x for x in stones]
        heapq.heapify(h)

        while len(h) > 1:
            stone1 = -heapq.heappop(h)
            stone2 = -heapq.heappop(h)

            if stone1 == stone2:
                continue
            else:
                stone1 -= stone2
                heapq.heappush(h, -stone1)
            
        if h:
            return -heapq.heappop(h)
        return 0