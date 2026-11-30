from collections import deque

class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        count = 0
        visited = set()
        def bfs(start_city):
            deq = deque([start_city])
            visited.add(start_city)
            while deq:
                city = deq.popleft()
                for other_city, conn in enumerate(isConnected[city]):
                    if conn == 1 and other_city not in visited:
                        visited.add(other_city)
                        deq.append(other_city)

        for city_i in range(len(isConnected)):
            if city_i not in visited:
                count += 1
                bfs(city_i)

        return count