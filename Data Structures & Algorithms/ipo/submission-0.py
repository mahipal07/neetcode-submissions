import heapq
from typing import List

class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: List[int], capital: List[int]) -> int:
        # Pair each project's capital requirement with its profit and sort by capital
        projects = sorted(zip(capital, profits))
        max_heap = []
        i = 0
        n = len(projects)

        for _ in range(k):
            # Push all newly affordable projects into the max-heap (negated for Python's min-heap)
            while i < n and projects[i][0] <= w:
                heapq.heappush(max_heap, -projects[i][1])
                i += 1

            # If no projects are affordable, stop early
            if not max_heap:
                break

            # Pick the project with the largest profit and add it to current capital
            w += -heapq.heappop(max_heap)

        return w
