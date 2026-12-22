# Last updated: 12/22/2026, 10:16:06 PM
1class Solution:
2    def search(self, nums: list[int], target: int) -> int:
3        left = 0
4        right = len(nums) - 1
5
6        while left <= right:
7            mid = left + (right - left) // 2
8
9            if nums[mid] == target:
10                return mid
11            elif nums[mid] < target:
12                left = mid + 1
13            else:
14                right = mid - 1
15
16        return -1