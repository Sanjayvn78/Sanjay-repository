# Last updated: 12/23/2026, 6:32:39 AM
1class Solution:
2    def longestPalindrome(self, s: str) -> int:
3        char_count = {}
4        for c in s:
5            char_count[c] = char_count.get(c, 0) + 1
6
7        length = 0
8        has_odd = False
9        
10        for count in char_count.values():
11            if count % 2 == 0:
12                length += count
13            else:
14                length += count - 1
15                has_odd = True
16        
17        if has_odd:
18            length += 1
19        
20        return length         