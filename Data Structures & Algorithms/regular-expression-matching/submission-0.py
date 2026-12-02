class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        from functools import cache

        @cache
        def dfs(i, j):
            if j == len(p):
                return i == len(s)

            match = i < len(s) and (
                s[i] == p[j] or p[j] == "."
            )

            if j + 1 < len(p) and p[j + 1] == "*":
                return (
                    dfs(i, j + 2) or          # Skip
                    (match and dfs(i + 1, j)) # Consume
                )

            if match:
                return dfs(i + 1, j + 1)

            return False

        return dfs(0, 0)
