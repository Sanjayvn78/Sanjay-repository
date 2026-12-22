# Last updated: 12/22/2026, 11:18:38 AM
1class Solution:
2    def permute(self, nums: List[int]) -> List[List[int]]:
3        if len(nums) == 1:
4            return [nums[:]]
5        
6        res = []
7
8        for _ in range(len(nums)):
9            n = nums.pop(0)
10            perms = self.permute(nums)
11
12            for p in perms:
13                p.append(n)
14            
15            res.extend(perms)
16            nums.append(n)
17        
18        return res
19            