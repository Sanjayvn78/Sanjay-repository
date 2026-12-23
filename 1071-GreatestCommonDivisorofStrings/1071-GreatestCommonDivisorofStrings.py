# Last updated: 12/23/2026, 8:20:34 AM
1class Solution:
2    def gcdOfStrings(self, str1: str, str2: str) -> str:
3
4        if str1 + str2 != str2 + str1:
5            return ""
6
7        def gcd(len1, len2):
8            while len2:
9                len1, len2 = len2, len1 % len2
10            return len1
11
12        return str1[:gcd(len(str1), len(str2))]