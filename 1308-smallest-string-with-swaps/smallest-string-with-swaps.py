from collections import deque

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        # строим граф из pairs
        s = list(s)
        n = len(s)
        graph = [[] for i in range(n)]

        for a, b in pairs:
            graph[a].append(b)
            graph[b].append(a)

        # обработка одной компоненты свзяности
        def dfs(vertex: int):
            stack = [vertex]
            visited.add(vertex)
            component = []
            
            while stack:
                v = stack.pop()
                component.append(v)

                for neighbour in graph[v]:
                    if neighbour not in visited:
                        visited.add(neighbour)
                        stack.append(neighbour)
            return component

        # находим каждую компоненту связности 
        visited = set()
        for i in range(n):
            if s[i] not in visited:
                component = dfs(i)
                
                # сортируем индексы чтоб на мин индекс ставить мин букву
                component.sort()
                chars = sorted(s[i] for i in component)

                for i, char in zip(component, chars):
                    s[i] = char
        return "".join(s)
