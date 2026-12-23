# Last updated: 12/23/2026, 9:40:30 AM
1class Solution:
2    def findIntersectionValues(self, n1: List[int], n2: List[int]) -> List[int]:
3        return [(Counter(n1) & Counter({n: 100 for n in n2})).total(), (Counter(n2) & Counter({n: 100 for n in n1})).total()]