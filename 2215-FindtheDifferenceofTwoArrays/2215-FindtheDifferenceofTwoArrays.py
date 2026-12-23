# Last updated: 12/23/2026, 9:22:15 AM
1class Solution(object):
2    def findDifference(self, nums1, nums2):
3        answer = [[],[]]
4        set1 = set(nums1)
5        set2 = set(nums2)
6
7        for num1 in set1:
8            if num1 not in set2:
9                answer[0].append(num1)
10        for num2 in set2:
11            if num2 not in set1:
12                answer[1].append(num2)
13                
14        return answer