# Last updated: 12/21/2026, 12:33:20 PM
1class Solution:
2    def construct2DArray(self, original: list[int], m: int, n: int) -> list[list[int]]:
3        if len(original) != m * n:
4            return []
5        return [original[i : i + n] for i in range(0, m * n, n)]
6