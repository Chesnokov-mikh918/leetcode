class Solution:
    def findJudge(self, n: int, trust: list[list[int]]) -> int:
        # частный случай
        if n == 1 and not trust:
            return 1

        # добавим 2 словаря, будем смотреть вершины у которых in равен n, а out 0
        in_count = dict()
        out_count = dict()
        
        # заполняем словари
        for out_, to_ in trust:
            in_count[to_] = in_count.get(to_, 0) + 1
            out_count[out_] = out_count.get(out_, 0) + 1

        # находим судью(ну или кто этот ваш town judje)
        for people in range(1, n + 1):
            if people not in out_count.keys() and people in in_count.keys() and in_count[people] == n - 1:
                return people

        return -1




