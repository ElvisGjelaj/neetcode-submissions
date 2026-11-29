class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        n = len(nums)
        memo = {}
        def solve(i, tally):
            if i == n:
                if tally == target:
                    return 1
                else:
                    return 0
            
            if (i, tally) in memo:
                return memo[(i, tally)]
            
            curr_num = nums[i] if i < n else 0
            add_neg = solve(i + 1, tally - curr_num)
            add_pos = solve(i + 1, tally + curr_num)

            memo[(i, tally)] = add_neg + add_pos
            return add_pos + add_neg
    
        return solve(0, 0)
            