# Last updated: 12/22/2026, 11:08:06 AM
1class Solution:
2    def fib(self, n: int) -> int:
3        a = 0
4        b = 1
5        for i in range(n):
6            c = a + b
7            a = b
8            b = c
9        return a