# Last updated: 12/23/2026, 9:04:07 AM
1class Solution:
2    def canChoose(self, groups: List[List[int]], nums: List[int]) -> bool:
3        i = 0
4        for grp in groups: 
5            for ii in range(i, len(nums)):
6                if nums[ii:ii+len(grp)] == grp: 
7                    i = ii + len(grp)
8                    break 
9            else: return False
10        return True