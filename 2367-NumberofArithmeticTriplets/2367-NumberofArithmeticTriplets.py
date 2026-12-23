# Last updated: 12/23/2026, 9:34:26 AM
1class Solution:
2    def arithmeticTriplets(self, nums: list[int], diff: int) -> int:
3        nums_set = set(nums)
4        visited = set()
5        ans = 0
6        for n in nums:
7            if n in visited:
8                continue
9            count = 0
10            next_num = n
11            while next_num in nums_set:
12                visited.add(next_num)
13                count += 1
14                next_num += diff
15            # print(n, count)
16            ans += max(0, count-2)
17
18        return ans