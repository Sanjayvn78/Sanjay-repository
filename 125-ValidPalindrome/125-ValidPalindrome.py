# Last updated: 12/23/2026, 6:29:16 AM
1class Solution:
2    def isPalindrome(self, s: str) -> bool:
3        s = ''.join(c.lower() for c in s if c.isalnum())
4        left = 0 
5        right = len(s) - 1
6
7        while left < right:
8            if s[left] != s[right]:
9                return False
10            left += 1
11            right -= 1
12
13        return True