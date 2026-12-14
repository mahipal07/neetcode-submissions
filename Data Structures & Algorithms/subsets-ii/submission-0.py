class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()  # Sort to bring duplicates together

        def backtrack(start: int, path: List[int]):
            res.append(path[:])  # Add a copy of the current subset

            for i in range(start, len(nums)):
                # Skip duplicate elements at the same decision level
                if i > start and nums[i] == nums[i - 1]:
                    continue
                
                path.append(nums[i])
                backtrack(i + 1, path)
                path.pop()  # Backtrack

        backtrack(0, [])
        return res
