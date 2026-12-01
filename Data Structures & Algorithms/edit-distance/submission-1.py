class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        n, m = len(word1) , len(word2)
        memo = {}

        def solve(i, j):
            if (i, j) in memo:
                return memo[(i, j)]

            if j == m:
                memo[(i, j)] = n - i
                return n - i
            if i == n:
                memo[(i, j)] = m - j
                return m - j
            

            if word1[i] == word2[j]:
                ops = solve(i + 1, j + 1)
                memo[(i, j)] = ops
                return ops

            else:
                ops =  1 + min(
                    solve(i + 1, j + 1), 
                    solve(i, j + 1),
                    solve(i + 1, j)
                )
                memo[(i, j)] = ops
                return ops
        
        return solve(0,0)
