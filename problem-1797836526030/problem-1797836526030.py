# Last updated: 12/21/2026, 12:32:06 PM
1class Solution:
2    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
3
4        m = len(matrix)
5        n = len(matrix[0])
6
7        low = 0
8        high = m * n - 1
9
10        while low <= high:
11            mid = (low + high) // 2
12
13            row = mid // n
14            col = mid % n
15
16            if matrix[row][col] == target:
17                return True
18
19            elif matrix[row][col] < target:
20                low = mid + 1
21
22            else:
23                high = mid - 1
24
25        return False