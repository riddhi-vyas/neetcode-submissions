class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        if not heights:
            return []
        rows = len(heights)
        cols = len(heights[0])
        pacific_set = set()
        atlantic_set = set()
        directions = [[0, -1], [0, 1], [-1, 0], [1, 0]]
        #Helper function
        def dfs(r, c, visited, prev_height):
            if (r < 0 or r >= rows or
                c < 0 or c >= cols or
                (r, c) in visited or
                heights[r][c] < prev_height):
                return
            visited.add((r, c))
            #dfs on neighbors
            for dr, dc in directions:
                nr = dr + r
                nc = dc + c
                dfs(nr, nc, visited, heights[r][c])
        for c in range(cols):
            dfs(0, c, pacific_set, heights[0][c])
            dfs(rows-1, c, atlantic_set, heights[rows-1][c])
        for r in range(rows):
            dfs(r, 0, pacific_set, heights[r][0])
            dfs(r, cols-1, atlantic_set, heights[r][cols-1])
        result = []
        for r in range(rows):
            for c in range(cols):
                if (r, c) in pacific_set and (r, c) in atlantic_set:
                    result.append([r, c])
        return result