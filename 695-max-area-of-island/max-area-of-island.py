from collections import deque

class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        visited = set()
        max_area = 0
        rows = len(grid)
        cols = len(grid[0])
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        def bfs(i, j):
            if i < 0 or i >= rows or j < 0 or j >= cols or (i, j) in visited or grid[i][j] == 0:
                return 0
            deq = deque([(i, j)])
            visited.add((i, j))
            sum_area = 0
            while deq:
                len_deq = len(deq)
                for o in range(len_deq):
                    row, col = deq.popleft()
                    if grid[row][col] == 1:
                        sum_area += 1

                        for x, y in directions:
                            if row + x >= 0 and row + x < rows and col + y >= 0 and col + y < cols and grid[row + x][col + y] == 1 and (row + x, col + y) not in visited:
                                deq.append((row + x, col + y))
                                visited.add((row + x, col + y))
            return sum_area
                     

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1 and (i, j) not in visited:
                    area = bfs(i, j)
                    max_area = max(max_area, area)

        return max_area