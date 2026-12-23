# Last updated: 12/23/2026, 8:53:52 AM
1class Solution:
2    def repeatedStringMatch(self, a, b):
3        repeat = (len(b)//len(a))
4        count = 1
5        while count <= repeat + 2:
6            if b in a*count:
7                return count
8            else:
9                count += 1
10        return -1