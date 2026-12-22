# Last updated: 12/22/2026, 11:36:19 AM
1class Solution:
2    def solveNQueens(self, n: int) -> List[List[str]]:
3        state= [["."] * n for _ in range(n)] # start with empty board
4        res=[]
5        
6        # for tracking the columns which already have a queen
7        visited_cols=set()
8        
9        # This will hold the difference of row and col
10        # This is required to identify diagonals
11        # specifically for diagonals with increasing row and increasing col pattern
12        # example: square (1,0) = 1-0 = 1
13        # squares in same diagonals will have same difference
14        # example: squares (0,0) and (8,8) are in the same diagonal
15        # as both have same difference which is `0`
16        
17        visited_diagonals=set()
18        
19        # This will hold the sum of row and col
20        # This is required to identify antidiagonals.
21        # specifically for diagonals with increasing row and decreasing col pattern
22        # the squares in same diagonal won't have the same difference.
23        # example: square (1,0) = 1-0 = 1
24        # squares in same diagonals will have same difference
25        # example: squares (0,7) and (1,6) are in the same diagonal
26        # as both have same sum which is `7`
27        visited_antidiagonals=set()
28        
29        def backtrack(r):
30            if r==n:                
31                res.append(["".join(row) for row in state])
32                return
33            
34            for c in range(n):
35                diff=r-c
36                _sum=r+c
37                
38                # If the current square doesn't have another queen in same column and diagonal.
39                if not (c in visited_cols or diff in visited_diagonals or _sum in visited_antidiagonals):                    
40                    visited_cols.add(c)
41                    visited_diagonals.add(diff)
42                    visited_antidiagonals.add(_sum)
43                    state[r][c]='Q' # place the queen
44                    backtrack(r+1) 
45
46                    # reset the path
47                    visited_cols.remove(c)
48                    visited_diagonals.remove(diff)
49                    visited_antidiagonals.remove(_sum)
50                    state[r][c]='.'                                
51
52        backtrack(0)
53        return res