from collections import deque

class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        # добавляем в очередь сразу все сгнившие и считаем нормальные
        deq = deque()
        n = len(grid[0])
        m = len(grid)
        all_count = 0
        visited = set()
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 2:
                    deq.append((i, j))
                    visited.add((i, j))
                    all_count += 1
                if grid[i][j] == 1:
                    all_count += 1

        # частный случай
        if all_count == 0:
            return 0
        
        # обрабатываем гниль
        minutes = 0
        directions = ((1, 0), (-1, 0), (0, 1), (0, -1))
        while deq:
            len_deq = len(deq)
            for i in range(len_deq):
                x, y = deq.popleft()

                # добавляем соседей если можно
                for dr, dc in directions:
                    if 0 <= x + dr < m and 0 <= y + dc < n and (x + dr, y + dc) not in visited and grid[x + dr][y + dc] != 0:
                        deq.append((x + dr, y + dc))
                        visited.add((x + dr, y + dc))
            
            minutes += 1

        return minutes - 1 if len(visited) == all_count else -1

