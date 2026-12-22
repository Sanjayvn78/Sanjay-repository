# Last updated: 12/22/2026, 10:13:31 PM
1class Solution(object):
2    def removeElement(self, nums, val):
3        while val in nums:
4            nums.remove(val)