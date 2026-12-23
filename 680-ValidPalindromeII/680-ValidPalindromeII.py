# Last updated: 12/23/2026, 6:33:08 AM
1class Solution:
2    def validPalindrome(self, s: str) -> bool:
3            p1=0
4            p2=len(s)-1
5            while p1<=p2:
6                if s[p1]!=s[p2]:
7                    string1=s[:p1]+s[p1+1:]
8                    string2=s[:p2]+s[p2+1:]
9                    return string1==string1[::-1] or string2==string2[::-1]
10                p1+=1
11                p2-=1
12            return True