class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid:
            return 0
        rows = len(grid)
        cols = len(grid[0])
        directions = [[0,-1], [0,1], [-1,0], [1,0]]
        #Helper function
        def dfs(r, c):
            if (r < 0 or r >= rows or
                c < 0 or c >= cols or
                grid[r][c] == "0"):
                    return
            grid[r][c] = "0"
            #find neighbors
            for dr, dc in directions:
                nr = dr + r
                nc = dc + c
                dfs(nr, nc)
        #Main continues
        count = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1":
                    count += 1
                    dfs(r, c)
        return count