# Last updated: 12/22/2026, 10:31:53 PM
1class Solution:
2    def largestAltitude(self, gain: list[int]) -> int:
3        maxhigh = 0
4        high = 0
5        for i in gain:
6            high += i
7            maxhigh = max(maxhigh,high)
8        return maxhigh 