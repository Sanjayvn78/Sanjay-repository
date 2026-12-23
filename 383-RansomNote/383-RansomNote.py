# Last updated: 12/23/2026, 6:31:09 AM
1class Solution:
2    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
3        maga_hash = {}
4
5        for c in magazine:
6            maga_hash[c] = 1 + maga_hash.get(c, 0)
7
8        for c in ransomNote:
9            if c not in maga_hash or maga_hash[c] <= 0:
10                return False
11            maga_hash[c] -= 1
12        
13        return True