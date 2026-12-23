# Last updated: 12/23/2026, 9:29:14 AM
1class Solution:
2    def repeatedCharacter(self, s: str) -> str:
3        sett = set()
4        for i in s:
5            if i not in sett:
6                sett.add(i)
7            else:
8                return i