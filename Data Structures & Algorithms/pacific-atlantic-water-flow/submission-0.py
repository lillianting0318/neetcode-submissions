class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows, cols = len(heights), len(heights[0])
        pac, atl = set(), set()

        def dfs(r, c, visited):
            visited.add((r, c)) 
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if (nr >= 0 and nc >= 0 and nr < rows and nc < cols and (nr, nc) not in visited and heights[nr][nc] >= heights[r][c]):
                    dfs(nr, nc, visited)

        for c in range(cols):
            dfs(0, c, pac)
        for r in range(rows):
            dfs(r, 0, pac)

        for c in range(cols):
            dfs(rows - 1, c, atl)
        for r in range(rows):
            dfs(r, cols - 1, atl)

        res = []
        for c in range(cols):
            for r in range(rows):
                if (r, c) in pac and (r, c) in atl:
                    res.append([r, c])

        return res