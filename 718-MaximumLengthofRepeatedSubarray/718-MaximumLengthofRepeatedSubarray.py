# Last updated: 12/23/2026, 9:02:34 AM
1class Solution:
2    def findLength(self, nums1: List[int], nums2: List[int]) -> int:
3        strnum2 = ''.join([chr(x) for x in nums2])
4        strmax = ''
5        ans = 0
6        for num in nums1:
7            strmax += chr(num)
8            if strmax in strnum2:
9                ans = max(ans,len(strmax))
10            else:
11                strmax = strmax[1:]
12        return ans