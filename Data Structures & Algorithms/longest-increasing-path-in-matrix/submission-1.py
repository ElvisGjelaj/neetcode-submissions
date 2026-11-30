class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        ROWS, COLS = len(matrix), len(matrix[0])
        directions = [(1, 0), (-1, 0), (0, -1), (0, 1)]
        champ_path = 0
        memo = {}

        def solve(ni, nj):

            if (ni, nj) in memo:
                return memo[(ni, nj)]

            max_path = 0

            for r, c in directions:
                nr, nc = ni + r, nj + c
                if (0 <= nr < ROWS and 0 <= nc < COLS 
                and matrix[nr][nc] > matrix[ni][nj]):
                    max_path = max(max_path, solve(nr, nc))
            
            memo[(ni, nj)] = max_path + 1
            return max_path + 1
        
        for i in range(ROWS):
            for j in range(COLS):
                champ_path = max(champ_path, solve(i, j))
        
        return champ_path
        


            


