# Last updated: 12/22/2026, 10:22:39 PM
1class Solution:
2    def findDuplicate(self, nums: List[int]) -> int:
3        seen = set()
4        for num in nums:
5            if num in seen:
6                return num
7            seen.add(num)