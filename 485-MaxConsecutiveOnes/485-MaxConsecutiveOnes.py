# Last updated: 12/22/2026, 10:10:06 PM
1class Solution:
2    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
3        res = 0
4        count = 0
5
6        for n in nums:
7            if n == 0:
8                count = 0
9            else:
10                count += 1
11            
12            if res < count:
13                res = count
14        
15        return res