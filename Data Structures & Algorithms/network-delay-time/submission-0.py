import collections
import heapq
from typing import List


class Solution:

    def networkDelayTime(
        self, times: List[List[int]], n: int, k: int
    ) -> int:
        # Build adjacency list: u -> list of (v, time)
        edges = collections.defaultdict(list)
        for u, v, w in times:
            edges[u].append((v, w))

        # Min-heap storing (current_time, node)
        min_heap = [(0, k)]
        visited = set()
        t = 0

        while min_heap:
            w1, n1 = heapq.heappop(min_heap)
            if n1 in visited:
                continue

            visited.add(n1)
            t = w1  # Update with the latest (maximum) shortest path time

            for n2, w2 in edges[n1]:
                if n2 not in visited:
                    heapq.heappush(min_heap, (w1 + w2, n2))

        return t if len(visited) == n else -1
