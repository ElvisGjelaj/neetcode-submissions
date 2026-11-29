class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        n, m = len(s1), len(s2)
        l = len(s3)
        memo = {}

        if n + m != l:
            return False

        def solve(i, j):
            if i == n and j == m:
                return True
            
            if (i, j) in memo:
                return memo[(i, j)]
            
            k = i + j
            
            take_s1 = (i < n and s1[i] == s3[k] and solve(i + 1, j))
            take_s2 = (j < m and s2[j] == s3[k] and solve(i, j + 1))
            memo[(i, j)] = take_s1 or take_s2

            return take_s1 or take_s2
        
        return solve(0,0)