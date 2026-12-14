class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        res = []
        
        def backtrack(start: int, comb: List[int]):
            # Base case: combination has reached length k
            if len(comb) == k:
                res.append(comb.copy())
                return
            
            # Pruning: only iterate while enough elements remain to reach length k
            need = k - len(comb)
            remain = n - start + 1
            available = remain - need
            
            for i in range(start, start + available + 1):
                comb.append(i)
                backtrack(i + 1, comb)
                comb.pop()  # Backtrack to explore the next number
                
        backtrack(1, [])
        return res
