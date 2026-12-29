import heapq
from typing import List

class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        rows, cols = len(heights), len(heights[0])
        min_heap = [(0, 0, 0)]  # (effort, row, col)
        visited = set()
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        
        while min_heap:
            diff, r, c = heapq.heappop(min_heap)
            
            if (r, c) in visited:
                continue
            visited.add((r, c))
            
            if r == rows - 1 and c == cols - 1:
                return diff
            
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in visited:
                    new_diff = max(diff, abs(heights[r][c] - heights[nr][nc]))
                    heapq.heappush(min_heap, (new_diff, nr, nc))
        
        return 0
