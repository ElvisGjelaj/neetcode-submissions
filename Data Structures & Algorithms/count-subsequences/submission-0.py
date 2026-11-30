class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        ns, nt = len(s), len(t)
        memo = {}

        def solve(i, target):
            if target == "":
                return 1
            
            if i >= ns:
                return 0
            
            if (i, target) in memo:
                return memo[(i, target)]

            subseqs = 0

            if s[i] == target[0]:
                subseqs += solve(i + 1, target[1:])
            subseqs += solve(i + 1, target)

            memo[(i, target)] = subseqs
            return subseqs
        
        return solve(0, t)

            



        