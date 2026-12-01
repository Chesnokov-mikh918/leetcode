from math import lcm

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        # короче, идея заключается в том, что есть монотонно неубывающая функция f(k) где f(k) = 
        # кол-ву ugly чисел от 1 до k включительно. Если мы реализуем такую функцию, то просто применим бин поиск к ней и за logn вызовов найдем ответ нужный. Для реализации f(k) мы берем и делим k на а, потом на b, потом на c, но мы посчитали таким образом несколько раз некоторые числа, например 2 и 3, мы у них 6 по два раза посчитаем. Поэтому надо это учесть - мы находим их НОК и делим k на НОК и вычтем это. Но таким образом мы вычтем вообще все числа для НОК(a, b, c), а 1 экземпляр то должен быть, так что добавим еще k // НОК(a, b, c). Ну и в целом готово.
        def f(k) -> int:
            return (k // a) + (k // b) + (k // c) - (k // lcm(a, b)) - (k // lcm(c, b)) - (k // lcm(a, c)) + (k // lcm(a, b, c))

        # а дальше бин поиск тк функция возрастающая
        left = 0
        right = 2*10**9

        while left <= right:
            middle = (left + right) // 2
            less_elements = f(middle)

            if less_elements < n:
                left = middle + 1
            elif less_elements > n:
                right = middle - 1
            else:
                if middle % a == 0 or middle % b == 0 or middle % c == 0:
                    return middle
                right = middle - 1