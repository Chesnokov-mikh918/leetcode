from collections import deque

class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        # построение хэш таблицы соседей
        neighbours = dict()
        for el1, el2 in edges:
            if el1 not in neighbours:
                neighbours[el1] = [el2]
            else:
                neighbours[el1].append(el2)
            if el2 not in neighbours:
                neighbours[el2] = [el1]
            else:
                neighbours[el2].append(el1)

        # основной обход списка ребер
        visited = set([source])
        deq = deque([source])
        while deq:
            len_deq = len(deq)
            for i in range(len_deq):
                vertex = deq.popleft()
                if vertex == destination:
                    return True
                # добавляем соседей в очередь
                if vertex not in neighbours:
                    return False
                for val in neighbours[vertex]:
                    if val not in visited:
                        deq.append(val)
                        # помечаем вершину как поcещенную
                        visited.add(val)    
        
        return False
        