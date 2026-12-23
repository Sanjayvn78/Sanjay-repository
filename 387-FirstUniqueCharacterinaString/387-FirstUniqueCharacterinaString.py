# Last updated: 12/23/2026, 6:30:42 AM
1class Solution:
2    def firstUniqChar(self, s: str) -> int:
3        freq = [0] * 26
4
5        for c in s:
6            freq[ord(c) - ord("a")] += 1
7        
8        for i, c in enumerate(s):
9            if freq[ord(c) - ord("a")] == 1:
10                return i
11        
12        return -1