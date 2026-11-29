class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        n = len(coins)
        memo = {}

        def solve(i, tally):
            if (i, tally) in memo:
                return memo[(i, tally)]

            if tally == amount:
                return 1

            if tally > amount or i >= n: 
                return 0
            
            take_stay = solve(i, tally + coins[i])
            leave = solve(i + 1, tally)
            memo[(i, tally)] = take_stay + leave

            return take_stay + leave
        
        return solve(0,0)