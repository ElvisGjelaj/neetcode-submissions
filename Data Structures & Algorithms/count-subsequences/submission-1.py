class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        ns, nt = len(s), len(t)
        memo = {}

        def solve(i, j):
            if j >= nt:
                return 1
            
            if i >= ns:
                return 0
            
            if (i, j) in memo:
                return memo[(i, j)]

            subseqs = 0

            if s[i] == t[j]:
                subseqs += solve(i + 1, j + 1)
            subseqs += solve(i + 1, j)

            memo[(i, j)] = subseqs
            return subseqs
        
        return solve(0, 0)

            



        