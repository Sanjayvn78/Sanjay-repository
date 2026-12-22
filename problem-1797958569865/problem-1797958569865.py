# Last updated: 12/22/2026, 10:26:09 PM
1class Solution:
2    def productExceptSelf(self, nums: List[int]) -> List[int]:
3        output = [1] * len(nums)
4        
5        left = 1
6        for i in range(len(nums)):
7            output[i] *= left
8            left *= nums[i]
9        
10        right = 1
11        for i in range(len(nums) - 1, -1, -1):
12            output[i] *= right
13            right *= nums[i]
14    
15        return output        