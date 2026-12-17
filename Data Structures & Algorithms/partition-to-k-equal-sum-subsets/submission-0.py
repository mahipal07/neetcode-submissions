class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        total = sum(nums)
        if total % k != 0:
            return False

        target = total // k
        nums.sort(reverse=True)

        if nums[0] > target:
            return False

        buckets = [0] * k

        def backtrack(i: int) -> bool:
            if i == len(nums):
                return True

            num = nums[i]
            for j in range(k):
                if buckets[j] + num <= target:
                    buckets[j] += num
                    if backtrack(i + 1):
                        return True
                    buckets[j] -= num

                # Pruning: if placing `num` in an empty bucket fails,
                # all remaining empty buckets will produce the same failure.
                if buckets[j] == 0:
                    break

            return False

        return backtrack(0)
