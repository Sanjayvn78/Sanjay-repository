# Last updated: 12/23/2026, 9:16:36 AM
1class Solution:
2    def checkIfExist(self, arr: List[int]) -> bool:
3        seen = {}  # Dictionary to store elements
4
5        for num in arr:  # Iterate over the array
6            # Check if 2 * num or num / 2 exists in the dictionary
7            if (2 * num in seen) or (num % 2 == 0 and num // 2 in seen):
8                return True  # Return true if the condition is met
9            # Add the current number to the dictionary
10            seen[num] = seen.get(num, 0) + 1
11
12        return False  # Return false if no such pair exists