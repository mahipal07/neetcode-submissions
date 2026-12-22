class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        # Track (trusted by count) - (trusts count) for each person 1..n
        scores = [0] * (n + 1)

        for a, b in trust:
            scores[a] -= 1  # a trusts someone, cannot be the judge
            scores[b] += 1  # b is trusted by someone

        for person in range(1, n + 1):
            if scores[person] == n - 1:
                return person

        return -1
