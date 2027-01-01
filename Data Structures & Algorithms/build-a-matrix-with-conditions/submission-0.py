from collections import deque
from typing import List


class Solution:
    def buildMatrix(
        self, k: int, rowConditions: List[List[int]], colConditions: List[List[int]]
    ) -> List[List[int]]:
        def topo_sort(conditions: List[List[int]]) -> List[int]:
            adj = [[] for _ in range(k + 1)]
            indegree = [0] * (k + 1)

            for u, v in conditions:
                adj[u].append(v)
                indegree[v] += 1

            q = deque(i for i in range(1, k + 1) if indegree[i] == 0)
            order = []

            while q:
                node = q.popleft()
                order.append(node)
                for nei in adj[node]:
                    indegree[nei] -= 1
                    if indegree[nei] == 0:
                        q.append(nei)

            return order if len(order) == k else []

        row_order = topo_sort(rowConditions)
        col_order = topo_sort(colConditions)

        if not row_order or not col_order:
            return []

        row_pos = {val: i for i, val in enumerate(row_order)}
        col_pos = {val: i for i, val in enumerate(col_order)}

        matrix = [[0] * k for _ in range(k)]
        for val in range(1, k + 1):
            matrix[row_pos[val]][col_pos[val]] = val

        return matrix
