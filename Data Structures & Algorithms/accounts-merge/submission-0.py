from collections import defaultdict
from typing import List


class UnionFind:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank = [1] * n

    def find(self, x: int) -> int:
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])  # Path compression
        return self.parent[x]

    def union(self, x: int, y: int) -> None:
        px, py = self.find(x), self.find(y)
        if px == py:
            return
        if self.rank[px] > self.rank[py]:
            self.parent[py] = px
            self.rank[px] += self.rank[py]
        else:
            self.parent[px] = py
            self.rank[py] += self.rank[px]


class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        uf = UnionFind(len(accounts))
        email_to_acc = {}  # email -> first account index

        # 1. Union accounts that share an email
        for i, acc in enumerate(accounts):
            for email in acc[1:]:
                if email in email_to_acc:
                    uf.union(i, email_to_acc[email])
                else:
                    email_to_acc[email] = i

        # 2. Group unique emails by their root account index
        email_group = defaultdict(list)
        for email, i in email_to_acc.items():
            leader = uf.find(i)
            email_group[leader].append(email)

        # 3. Format the result with the name and sorted emails
        res = []
        for i, emails in email_group.items():
            name = accounts[i][0]
            res.append([name] + sorted(emails))

        return res
