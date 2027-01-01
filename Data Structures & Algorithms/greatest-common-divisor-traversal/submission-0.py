class Solution:
    def canTraverseAllPairs(self, nums: List[int]) -> bool:
        n = len(nums)
        if n == 1:
            return True
        if 1 in nums:
            return False

        # Union-Find with path compression and union by size
        parent = list(range(n))
        size = [1] * n
        components = n

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(x: int, y: int) -> None:
            nonlocal components
            rx, ry = find(x), find(y)
            if rx == ry:
                return
            if size[rx] < size[ry]:
                rx, ry = ry, rx
            parent[ry] = rx
            size[rx] += size[ry]
            components -= 1

        # Build smallest prime factor (SPF) sieve up to max(nums)
        max_val = max(nums)
        spf = list(range(max_val + 1))
        for p in range(2, int(max_val**0.5) + 1):
            if spf[p] == p:
                for multiple in range(p * p, max_val + 1, p):
                    if spf[multiple] == multiple:
                        spf[multiple] = p

        # Map each prime factor to the first index that contains it
        prime_to_idx = {}
        for i, num in enumerate(nums):
            while num > 1:
                p = spf[num]
                if p in prime_to_idx:
                    union(i, prime_to_idx[p])
                else:
                    prime_to_idx[p] = i
                while num % p == 0:
                    num //= p

        return components == 1
