import heapq
from typing import List

class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        # Pair each task with its original index: (enqueueTime, processingTime, index)
        indexed_tasks = [(t[0], t[1], i) for i, t in enumerate(tasks)]
        indexed_tasks.sort()
        
        result = []
        min_heap = []  # Stores (processingTime, index)
        time = 0
        i = 0
        n = len(tasks)
        
        while len(result) < n:
            # If the CPU is idle and no tasks are queued, jump to the next task's enqueue time
            if not min_heap and i < n and time < indexed_tasks[i][0]:
                time = indexed_tasks[i][0]
            
            # Push all tasks that have arrived by the current time into the min-heap
            while i < n and indexed_tasks[i][0] <= time:
                heapq.heappush(min_heap, (indexed_tasks[i][1], indexed_tasks[i][2]))
                i += 1
            
            # Process the task with the shortest processing time (and smallest index on ties)
            proc_time, idx = heapq.heappop(min_heap)
            time += proc_time
            result.append(idx)
            
        return result
