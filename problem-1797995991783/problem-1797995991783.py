# Last updated: 12/23/2026, 8:49:51 AM
1class Solution:
2    def prefixCount(self, words: list[str], pref: str) -> int:
3        c = 0
4        n = len(pref)
5        for word in words:
6            if len(word) >= n and word[:n] == pref:
7                c += 1
8        return c