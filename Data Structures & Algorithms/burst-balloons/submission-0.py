from functools import cache

class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        nums = [1] + nums + [1]

        @cache
        def solve(l, r):
            best = 0
            for k in range(l + 1, r):
                best = max(best,
                    solve(l, k) + nums[l] * nums[k] * nums[r] + solve(k, r)
                )
            return best

        return solve(0, len(nums) - 1)