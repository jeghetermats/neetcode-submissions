import heapq
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        freq = {}
        for task in tasks:
            freq[task]=freq.get(task,0)+1
        heap = [(freq,task) for task,freq in freq.items()]
        heapq.heapify_max(heap)
        queue = []
        min_cycles = 0

        while heap or queue:

            if len(heap)>0:
                freq,task = heapq.heappop_max(heap)
                remaining_freq = freq-1
                if remaining_freq>0:
                    queue.append((remaining_freq,task,min_cycles+n))

            if len(queue)>0:
                freq,task,cooldown = queue[0]
                if cooldown == min_cycles:
                    heapq.heappush_max(heap,(freq,task))
                    del queue[0]

            min_cycles+=1
        return min_cycles