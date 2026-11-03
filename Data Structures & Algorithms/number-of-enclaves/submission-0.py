class Solution:
    def numEnclaves(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        dirs = [[1, 0], [-1, 0], [0, 1], [0, -1]]
        def invalid(r, c):
            if r < 0 or c < 0 or r == ROWS or c == COLS:
                return True
        def dfs(r, c):
            good = True
            nonlocal cur
            cur += 1
            visited.add((r, c))
            for dr, dc in dirs:
                newR, newC = r + dr, c + dc
                if invalid(newR, newC): 
                    good = False
                    continue
                if (newR, newC) in visited or grid[newR][newC] == 0: continue

                if not dfs(newR, newC): good = False
            return good

        res = 0
        visited = set()
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1 and (r, c) not in visited:
                    cur = 0
                    if dfs(r, c): res += cur
        return res