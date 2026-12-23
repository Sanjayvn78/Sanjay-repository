# Last updated: 12/23/2026, 8:58:46 AM
1class Solution:
2    def countMatchingSubarrays(self, v, p):
3        n, m, ans = len(v), len(p), 0
4        for i in range(n):
5            f = 0
6            if i + m >= n:
7                break
8            for j in range(i, i + m):
9                if p[j - i] == -1 and v[j] > v[j + 1]:
10                    continue
11                if p[j - i] == 0 and v[j] == v[j + 1]:
12                    continue
13                if p[j - i] == 1 and v[j] < v[j + 1]:
14                    continue
15                f = 1
16                break
17            if f == 0:
18                ans += 1
19        return ans