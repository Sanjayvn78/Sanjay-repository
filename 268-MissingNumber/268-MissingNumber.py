# Last updated: 12/22/2026, 10:12:26 PM
1class Solution:
2    def missingNumber(self, nums: list[int]) -> int:
3        n = len(nums)
4        total_sum = n * (n + 1) // 2
5        actual_sum = sum(nums)
6        return total_sum - actual_sum