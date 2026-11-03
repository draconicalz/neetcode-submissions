class Solution:
    def closedIsland(self, grid: List[List[int]]) -> int:
        sys.setrecursionlimit(10000000)
        ROWS, COLS = len(grid), len(grid[0])
        visited = set()
        dirs = [[1, 0], [-1, 0], [0, 1], [0, -1]]
        def invalid(i, j):
            if i < 0 or j < 0 or i == ROWS or j == COLS: return True

        def dfs(i, j):
            visited.add((i, j))
            good = True
            for dr, dc in dirs:
                newR, newC = i + dr, j + dc
                if invalid(newR, newC): 
                    good = False
                    continue

                if grid[newR][newC] == 1 or (newR, newC) in visited: continue

                if not dfs(newR, newC): good = False
            return good
        res = 0
        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == 0 and (i, j) not in visited:
                    if dfs(i, j): res += 1
        
        return res
