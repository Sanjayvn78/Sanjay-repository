# Last updated: 12/22/2026, 10:31:10 PM
1class Solution:
2    def pivotIndex(self, nums: List[int]) -> int:
3        sum_ = 0
4        for k in range(len(nums)):
5            sum_ += nums[k]
6        sum2 = 0
7        sum_ -= nums[0]
8        if sum_ == sum2:
9            return 0
10        for i in range(len(nums) - 1):
11            sum2 += nums[i]
12            sum_ -= nums[i + 1]
13            if sum_ == sum2:
14                return i + 1
15        return -1