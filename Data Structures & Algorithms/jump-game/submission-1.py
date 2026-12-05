from functools import cache

class Solution:
    def canJump(self, nums: List[int]) -> bool:
        n = len(nums)

        @cache
        def dp(i):

            if i >= n - 1:
                return True
            
            jmp_pwr = nums[i]
            end = False

            for jmp in range(1, jmp_pwr + 1):
                end = max(end, dp(i + jmp))
            
            return end
        
        return dp(0)