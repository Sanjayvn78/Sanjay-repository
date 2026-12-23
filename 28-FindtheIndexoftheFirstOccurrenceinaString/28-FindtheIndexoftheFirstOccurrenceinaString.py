# Last updated: 12/23/2026, 6:32:13 AM
1class Solution:
2    def strStr(self, haystack: str, needle: str) -> int:
3
4        if len(haystack) < len(needle):
5            return -1
6
7        for i in range(len(haystack)):
8            if haystack[i:i+len(needle)] == needle:
9                return i
10
11        return -1 