class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        # будем использовать топологическую сортировку через алгоритм Кана дважды
        # один для групп, второй для элементов before
        # сначала построим оба графа
        graph1 = [[] for i in range(n)]
        for i in range(n):
            for j in beforeItems[i]:
                graph1[j].append(i)

        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        graph2 = [[] for i in range(m)]
        for i in range(n):
            for j in beforeItems[i]:
                if group[i] != group[j]:
                    graph2[group[j]].append(group[i])

        def topological_sort(graph):
            degree = [0] * len(graph)

            for i in range(len(graph)):
                for j in graph[i]:
                    degree[j] += 1

            deq = deque()
            for i in range(len(degree)):
                if degree[i] == 0:
                    deq.append(i)

            ans = []
            while deq:
                v = deq.popleft()
                ans.append(v)
                for u in graph[v]:
                    degree[u] -= 1

                    if degree[u] == 0:
                        deq.append(u)
            
            return ans

        order1 = topological_sort(graph1)
        order2 = topological_sort(graph2)

        if len(order1) != n or len(order2) != m:
            return []

        groups = [[] for i in range(m)]

        for i in order1:
            groups[group[i]].append(i)

        ans = []
        for i in order2:
            ans.extend(groups[i])

        return ans

        
        
        