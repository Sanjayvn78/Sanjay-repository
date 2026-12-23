# Last updated: 12/23/2026, 6:34:12 AM
1class Solution:
2    def reverseWords(self, s: str) -> str:
3        words = s.split()
4        left, right = 0, len(words) - 1
5
6        while left < right:
7            words[left], words[right] = words[right], words[left]
8            left += 1
9            right -= 1
10
11        return " ".join(words) 