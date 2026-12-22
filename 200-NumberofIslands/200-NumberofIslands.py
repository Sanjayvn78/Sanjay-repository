# Last updated: 12/22/2026, 11:20:09 AM
1class Solution:
2    def numIslands(self, grid: List[List[str]]) -> int:
3        islands = 0
4        visited = set()
5        rows, cols = len(grid), len(grid[0])
6
7        def bfs(r, c):
8            q = deque()
9            visited.add((r, c))
10            q.append((r, c))
11
12            while q:
13                row, col = q.popleft()
14                directions = [[1,0],[-1,0],[0,1],[0,-1]]
15
16                for dr, dc in directions:
17                    r, c = row + dr, col + dc
18                    if 0 <= r < rows and 0 <= c < cols and grid[r][c] == "1" and (r, c) not in visited:
19                        q.append((r, c))
20                        visited.add((r, c))
21
22        for r in range(rows):
23            for c in range(cols):
24                if grid[r][c] == "1" and (r, c) not in visited:
25                    islands += 1
26                    bfs(r, c)
27
28        return islands