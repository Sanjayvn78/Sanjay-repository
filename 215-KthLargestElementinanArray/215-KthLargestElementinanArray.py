# Last updated: 12/22/2026, 11:22:41 AM
1class Solution:
2    def findKthLargest(self, nums, k):
3        return sorted(nums, reverse=True)[k-1]