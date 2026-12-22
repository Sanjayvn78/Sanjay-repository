# Last updated: 12/22/2026, 10:30:26 PM
1class NumArray:
2    
3    def __init__(self, nums: list[int]):
4        self.prefix = []
5        total = 0
6        for num in nums:
7            total += num
8            self.prefix.append(total)
9
10    def sumRange(self, left: int, right: int) -> int:
11        if left == 0:
12            return self.prefix[right]
13
14        return self.prefix[right] - self.prefix[left - 1]
15        
16
17
18# Your NumArray object will be instantiated and called as such:
19# obj = NumArray(nums)
20# param_1 = obj.sumRange(left,right)