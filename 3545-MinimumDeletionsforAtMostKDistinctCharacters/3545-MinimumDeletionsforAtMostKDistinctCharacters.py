# Last updated: 12/23/2026, 2:35:01 PM
1class Solution:
2    def minDeletion(self, s: str, k: int) -> int:
3        counts = sorted(Counter(s).values(), reverse=True)
4        return sum(counts[k:])