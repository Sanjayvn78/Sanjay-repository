# Last updated: 12/23/2026, 9:19:00 AM
1class Solution:
2    from collections import Counter
3    def sumOfUnique(self, nums: List[int]) -> int:
4        sum = 0
5        unique = Counter(nums)
6        for key, val in unique.items():
7            if(val == 1):
8                sum += key
9        return sum
10        
11