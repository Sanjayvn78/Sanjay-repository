# Last updated: 12/22/2026, 10:33:14 PM
1class Solution:
2    def maxScore(self, s: str) -> int:
3        max_score = count_zeros_left = 0
4        count_ones_right = s.count('1')
5
6        for i in range(len(s) - 1):
7            count_zeros_left += s[i] == '0'
8            count_ones_right -= s[i] == '1'
9            max_score = max(max_score, count_zeros_left + count_ones_right)
10
11        return max_score