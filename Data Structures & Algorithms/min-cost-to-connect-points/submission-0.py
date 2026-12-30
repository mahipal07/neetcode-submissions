import heapq
from typing import List


class Solution:

  def minCostConnectPoints(self, points: List[List[int]]) -> int:
    n = len(points)
    visited = set()
    min_heap = [(0, 0)]  # (cost, point_index)
    total_cost = 0

    while len(visited) < n:
      cost, i = heapq.heappop(min_heap)
      if i in visited:
        continue

      visited.add(i)
      total_cost += cost

      # Push edges from point i to all unvisited points
      xi, yi = points[i]
      for j in range(n):
        if j not in visited:
          xj, yj = points[j]
          dist = abs(xi - xj) + abs(yi - yj)
          heapq.heappush(min_heap, (dist, j))

    return total_cost
