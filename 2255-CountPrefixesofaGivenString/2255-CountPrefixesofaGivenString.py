# Last updated: 12/23/2026, 8:50:29 AM
1class Solution:
2    def countPrefixes(self, words: List[str], s: str) -> int:
3        count = 0
4        ans = ""
5        for char in s:
6            ans += char
7            if ans in words:
8                count += words.count(ans)
9        return count