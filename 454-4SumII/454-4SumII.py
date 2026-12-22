# Last updated: 12/22/2026, 9:38:03 AM
1class Solution:
2    def fourSumCount(self, nums1, nums2, nums3, nums4):
3        count = {}
4
5        for i in nums1:
6            for j in nums2:
7                total = i + j
8                count[total] = count.get(total, 0) + 1
9
10        result = 0
11
12        for i in nums3:
13            for j in nums4:
14                total = -(i + j)
15
16                if total in count:
17                     result += count[total]
18
19        return result