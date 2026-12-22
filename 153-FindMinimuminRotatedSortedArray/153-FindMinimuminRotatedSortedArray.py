# Last updated: 12/22/2026, 10:20:15 PM
1class Solution:
2    def findMin(self, nums: List[int]) -> int:
3        return nums[0 if len(nums)==1 else bisect_right(nums, False, key=lambda y: y<nums[0])%len(nums)]
4              