# Last updated: 12/23/2026, 9:36:11 AM
1class Solution:
2    def distinctAverages(self, nums: List[int]) -> int:
3        nums.sort()
4        y = {}
5        for i in range(len(nums) // 2):
6            x = nums[i]
7            x += nums[len(nums) - 1 - i]
8            x /= 2
9            if y.get(x, 0) == 0:
10                y[x] = 1
11        return len(y)