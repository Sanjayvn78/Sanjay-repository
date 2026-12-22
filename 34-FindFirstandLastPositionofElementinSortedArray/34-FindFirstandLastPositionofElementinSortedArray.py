# Last updated: 12/22/2026, 10:21:50 PM
1class Solution:
2    def lowerbound(self,nums,target):
3        n=len(nums)
4        l=0
5        r=n-1
6        ans=n
7        while l<=r:
8            mid=(l+r)//2
9            if nums[mid]>=target:
10                ans=mid
11                r=mid-1
12            else:
13                l=mid+1
14
15        return ans
16    
17    def upperbound(self,nums,target):
18        n=len(nums)
19        l=0
20        r=n-1
21        ans=n
22        while l<=r:
23            mid=(l+r)//2
24            if nums[mid]>target:
25                ans=mid
26                r=mid-1
27            else:
28                l=mid+1
29        return ans
30
31    def searchRange(self, nums: list[int], target: int) -> list[int]:
32        lb=self.lowerbound(nums,target)
33        ub=self.upperbound(nums,target)
34        
35        if lb==ub:
36            return [-1,-1]
37        else:
38            return [lb,ub-1]