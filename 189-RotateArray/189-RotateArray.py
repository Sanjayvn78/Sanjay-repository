# Last updated: 12/22/2026, 10:16:49 PM
1class Solution(object):
2   def rotate(self, nums, k):
3       # Get the actual number of rotations
4       k = k % len(nums)      
5       # Get the number of elements to move from the end to the beginning
6       r = len(nums) - k
7       # Store the elements to move
8       new = nums[0:r]
9       # Remove the elements from the beginning
10       nums[0:r] = []
11       # Append the stored elements to the end
12       nums.extend(new)