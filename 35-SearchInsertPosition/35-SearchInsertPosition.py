# Last updated: 12/22/2026, 10:15:06 PM
1
2class Solution:
3    def searchInsert(self, nums: List[int], target: int) -> int:
4        if not nums:
5            return 0
6        
7        for i, num in enumerate(nums):
8            if num >= target:
9                return i
10        
11        return len(nums)