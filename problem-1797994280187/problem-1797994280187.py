# Last updated: 12/23/2026, 8:21:20 AM
1class Solution:
2    def numOfStrings(self, patterns, word):
3        count = 0
4        for i in patterns:
5            if i in word:
6                count += 1
7        return count