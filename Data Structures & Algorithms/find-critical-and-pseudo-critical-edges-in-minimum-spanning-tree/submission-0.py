from typing import List

class UnionFind:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank = [1] * n
        self.components = n

    def find(self, x: int) -> int:
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, x: int, y: int) -> bool:
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return False
        if self.rank[rx] < self.rank[ry]:
            rx, ry = ry, rx
        self.parent[ry] = rx
        self.rank[rx] += self.rank[ry]
        self.components -= 1
        return True


class Solution:
    def findCriticalAndPseudoCriticalEdges(self, n: int, edges: List[List[int]]) -> List[List[int]]:
        # Preserve original indices before sorting by weight
        indexed_edges = [(a, b, w, i) for i, (a, b, w) in enumerate(edges)]
        indexed_edges.sort(key=lambda x: x[2])

        def build_mst(skip_idx: int = -1, force_edge=None) -> float:
            uf = UnionFind(n)
            total_weight = 0
            force_idx = -1

            if force_edge is not None:
                a, b, w, force_idx = force_edge
                if uf.union(a, b):
                    total_weight += w

            for a, b, w, idx in indexed_edges:
                if idx == skip_idx or idx == force_idx:
                    continue
                if uf.union(a, b):
                    total_weight += w

            return total_weight if uf.components == 1 else float("inf")

        baseline = build_mst()
        critical, pseudo_critical = [], []

        for edge in indexed_edges:
            idx = edge[3]
            if build_mst(skip_idx=idx) > baseline:
                critical.append(idx)
            elif build_mst(force_edge=edge) == baseline:
                pseudo_critical.append(idx)

        return [critical, pseudo_critical]
