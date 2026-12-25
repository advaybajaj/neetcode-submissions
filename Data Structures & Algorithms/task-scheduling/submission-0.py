import heapq
from collections import deque

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        
        d = dict()
        for task in tasks:
            if task not in d:
                d[task] = 1
            else:
                d[task] += 1
        
        ready = []

        for key in d:
            heapq.heappush(ready, (-d[key], key))

        time = 0

        waiting = deque()

        while ready or waiting:
            time += 1
            
            if ready:
                freq, name = heapq.heappop(ready)
                freq = (-1 * freq) - 1
                if freq > 0:
                    waiting.append((freq, time + n, name))
            if waiting and waiting[0][1] == time:
                freq, _, name = waiting.popleft()
                heapq.heappush(ready, (-freq, name))

        return time