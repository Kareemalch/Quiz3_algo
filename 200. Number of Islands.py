from collections import deque

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        self.grid = grid
        self.rows = len(grid)
        self.cols = len(grid[0])

        islands = 0

        for r in range(self.rows):
            for c in range(self.cols):
                if grid[r][c] == "1":   # found new island
                    islands += 1
                    self.bfs(r, c)      # sink the whole island

        return islands

    def bfs(self, r, c):
        queue = deque([(r, c)])
        self.grid[r][c] = "0"           # mark visited

        while queue:
            row, col = queue.popleft()

            for nr, nc in self.neighbors(row, col):
                if self.grid[nr][nc] == "1":
                    self.grid[nr][nc] = "0"
                    queue.append((nr, nc))

    def neighbors(self, row, col):
        # up, down, left, right (only if inside the grid)
        for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            nr, nc = row + dr, col + dc
            if 0 <= nr < self.rows and 0 <= nc < self.cols:
                yield nr, nc
