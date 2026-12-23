# Last updated: 12/23/2026, 6:28:29 AM
1class Solution:
2    def reverseString(self, s: list[str]) -> None:
3        left = 0
4        right = len(s) - 1
5
6        while left < right:
7            s[left], s[right] = s[right], s[left]
8            left += 1
9            right -= 1
10        
11        return s