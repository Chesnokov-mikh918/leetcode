from collections import deque

class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        # делаем через алгоритм Кана
        deq = deque()
        degrees = [0] * numCourses

        # составляем список смежности, первый элемент входящая, второй исходящая
        dependents = [[] for _ in range(numCourses)]
        for i in range(len(prerequisites)):
            degrees[prerequisites[i][0]] += 1
            dependents[prerequisites[i][1]].append(prerequisites[i][0])
        # dependents = [(), (0)]
        # degrees = [0, 0]
        for i in range(len(degrees)):
            if degrees[i] == 0:
                deq.append(i)

        # deq = [1]
        while deq:
            v = deq.popleft() 
            for i in dependents[v]:
                degrees[i] -= 1
                if degrees[i] == 0:
                    deq.append(i)

        # если прошли все вершины, то у всех степень 0 должна быть
        for i in degrees:
            if i != 0:
                return False

        return True