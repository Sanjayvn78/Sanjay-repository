# Last updated: 12/22/2026, 10:11:42 PM
1class Solution:
2    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
3        numbers = set(nums)
4        res = []
5
6        for n in range(1, len(nums) + 1):
7            if n not in numbers:
8                res.append(n)
9        
10        return res