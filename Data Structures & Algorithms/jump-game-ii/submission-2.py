class Solution:
    def jump(self, nums: List[int]) -> int:
        jumps = 0
        cur_end = 0      # end of the window reachable with `jumps` jumps
        farthest = 0     # farthest reach seen from inside the current window
        
        for i in range(len(nums) - 1):   # stop before last index
            farthest = max(farthest, i + nums[i])
            if i == cur_end:             # finished scanning this window
                jumps += 1
                cur_end = farthest
        return jumps