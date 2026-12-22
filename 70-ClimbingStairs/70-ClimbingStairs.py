# Last updated: 12/22/2026, 11:09:34 AM
1class Solution:
2    def climbStairs(self, n: int) -> int:
3        if n <= 3: return n
4
5        prev1 = 3
6        prev2 = 2
7        cur = 0
8
9        for _ in range(3, n):
10            cur = prev1 + prev2
11            prev2 = prev1
12            prev1 = cur
13        
14        return cur