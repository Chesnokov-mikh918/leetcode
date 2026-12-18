class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        visited = set()
        coords = list()
        n = len(land[0])
        m = len(land)
        max_row, max_col = 0, 0

        def dfs(i, j):
            if i >= m or j >= n or land[i][j] == 0 or (i, j) in visited:
                return
            
            visited.add((i, j))
            nonlocal max_row, max_col
            max_row = max(max_row, i)
            max_col = max(max_col, j)

            dfs(i + 1, j)
            dfs(i, j + 1)

        for i in range(m):
            for j in range(n):
                if land[i][j] == 1 and (i, j) not in visited:
                    new_el = list()
                    new_el.append(i)
                    new_el.append(j)
                    dfs(i, j)
                    new_el.append(max_row)
                    new_el.append(max_col)
                    coords.append(new_el)
                    max_row = 0
                    max_col = 0

        return coords
                    

