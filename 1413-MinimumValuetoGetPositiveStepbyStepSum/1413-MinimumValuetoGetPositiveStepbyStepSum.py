# Last updated: 12/22/2026, 10:32:34 PM
1class Solution:
2    def minStartValue(self, nums: List[int]) -> int:
3        mn, n = nums[0], len(nums)
4        for i in range(1, n):
5            nums[i] += nums[i - 1]
6            mn = min(mn, nums[i])
7        if mn >= 0:
8            return 1
9        return -mn + 1