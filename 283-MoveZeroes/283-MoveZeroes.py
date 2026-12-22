# Last updated: 12/22/2026, 11:13:05 AM
1class Solution:
2    def moveZeroes(self, nums: List[int]) -> None:
3        nonzero, i = 0, 0  # Initialize pointers
4        n = len(nums)
5        while i < n:
6            if nums[i] != 0:
7                # Swap non-zero element with the element at the `nonzero` pointer
8                nums[i], nums[nonzero] = nums[nonzero], nums[i]
9                nonzero += 1  # Move `nonzero` pointer
10            i += 1  # Move `i` pointer