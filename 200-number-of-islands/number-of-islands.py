class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visited = set()
        count_islands = 0
        n = len(grid)
        m = len(grid[0])

        # вспомогательная функция
        def bfs(i, j):
            if i < 0 or i >= len(grid) or j < 0 or j >= len(grid[0]) or (i, j) in visited or grid[i][j] == '0':
                return
            visited.add((i, j))
            bfs(i + 1, j)
            bfs(i - 1, j)
            bfs(i, j + 1)
            bfs(i, j - 1)

        for i in range(n):
            for j in range(m):
                if grid[i][j] == '1' and (i, j) not in visited:
                    count_islands += 1
                    bfs(i, j)
        return count_islands