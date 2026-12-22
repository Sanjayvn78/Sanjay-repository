# Last updated: 12/22/2026, 11:29:22 AM
1class Solution:
2    def minDistance(self, word1: str, word2: str) -> int:
3        cache = {}
4
5        def dp(i, j):
6            if (i, j) in cache:
7                return cache[(i, j)]
8
9            if i == 0:
10                return j
11            if j == 0:
12                return i
13
14            if word1[i - 1] == word2[j - 1]:
15                res = dp(i - 1, j - 1)
16            else:
17                res = 1 + min(
18                    dp(i - 1, j),      # Delete
19                    dp(i, j - 1),      # Insert
20                    dp(i - 1, j - 1)   # Replace
21                )
22
23            cache[(i, j)] = res
24            return res
25
26        return dp(len(word1), len(word2))