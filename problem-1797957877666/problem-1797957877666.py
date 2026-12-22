# Last updated: 12/22/2026, 10:14:37 PM
1class Solution:
2    def removeDuplicates(self, nums: list[int]) -> int:
3        if not nums:
4            return 0
5
6        unique = 1
7        i = 1
8        a = len(nums)
9
10        while i < a:
11            if nums[i] != nums[i-1]:
12                nums[unique] = nums[i]
13                unique += 1
14            i += 1
15
16        return unique