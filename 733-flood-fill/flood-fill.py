from collections import deque

class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        # храним координаты клеток в деке
        start = image[sr][sc]
        visited = set((sr, sc))
        deq = deque([(sr, sc)])
        n = len(image[0])
        m = len(image)
        while deq:
            len_deq = len(deq)
            for i in range(len_deq):
                x, y = deq.popleft()
                # закрашиваем текущую
                image[x][y] = color
                # проверка для новых клеток
                if x - 1 >= 0 and image[x-1][y] == start and (x - 1, y) not in visited:
                    deq.append((x - 1, y))
                    visited.add((x - 1, y))
                if x + 1 < m and image[x+1][y] == start and (x + 1, y) not in visited:
                    deq.append((x + 1, y))
                    visited.add((x + 1, y))
                if y - 1 >= 0 and image[x][y-1] == start and (x, y - 1) not in visited:
                    deq.append((x, y - 1))
                    visited.add((x, y - 1))
                if y + 1 < n and image[x][y+1] == start and (x, y + 1) not in visited:
                    deq.append((x, y + 1))
                    visited.add((x, y + 1))
        return image
                  


