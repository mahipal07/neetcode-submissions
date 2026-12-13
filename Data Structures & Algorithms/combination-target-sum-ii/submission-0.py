class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        candidates.sort()

        def backtrack(start: int, path: List[int], total: int):
            if total == target:
                res.append(path.copy())
                return
            if total > target:
                return

            for i in range(start, len(candidates)):
                # Skip duplicate elements at the same recursion depth
                if i > start and candidates[i] == candidates[i - 1]:
                    continue
                
                # Early termination since the array is sorted
                if total + candidates[i] > target:
                    break

                path.append(candidates[i])
                backtrack(i + 1, path, total + candidates[i])
                path.pop()

        backtrack(0, [], 0)
        return res
