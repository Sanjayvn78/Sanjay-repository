# Last updated: 12/23/2026, 9:39:25 AM
1class Solution:
2    def distinctDifferenceArray(self, nums: List[int]) -> List[int]:
3        ans=[]
4        for i in range(len(nums)):
5            l=[]
6            m=[]
7            c=0
8            v=0
9            for j in range(i+1):
10                if nums[j] not in l:
11                    l.append(nums[j])
12                    c+=1
13            for k in range(i+1,len(nums)):
14                if nums[k] not in m:
15                    m.append(nums[k])
16                    v+=1
17            b=c-v
18            ans.append(b)
19        return ans
20            