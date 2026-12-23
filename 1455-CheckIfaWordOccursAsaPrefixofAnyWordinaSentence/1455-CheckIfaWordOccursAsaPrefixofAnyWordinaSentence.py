# Last updated: 12/23/2026, 8:49:06 AM
1class Solution:
2    def isPrefixOfWord(self, s: str, t: str) -> int:
3        s=' '+s
4        t=' '+t
5        n, m=len(s), s.find(t)
6        if m==-1: return -1
7        return 1+s[:m].count(' ')
8        