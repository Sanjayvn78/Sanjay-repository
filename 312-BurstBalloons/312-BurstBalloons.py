# Last updated: 12/22/2026, 11:38:17 AM
1class Solution:
2    def maxCoins(self, nums: List[int]) -> int:
3        # 1. Pad with 1 at both ends
4        balloons = [1] + nums + [1]
5        n = len(balloons)
6        
7        # 2. dp[i][j] = max coins collectable by bursting all balloons
8        #    strictly between i and j (i and j themselves remain unburst).
9        dp = [[0] * n for _ in range(n)]
10        
11        # 3. Build up from shorter intervals to longer ones
12        #    `length` is the distance between left and right pointers
13        for length in range(2, n):              # minimum meaningful window is size 2
14            for left in range(0, n - length):
15                right = left + length
16                # 4. Try bursting each possible k last in (left, right)
17                best = 0
18                for k in range(left + 1, right):
19                    # coins from bursting k when neighbors are left and right
20                    # The last three balloons standing will be left, k, and right
21                    gain = balloons[left] * balloons[k] * balloons[right]
22                    # plus coins from subproblems [left..k] and [k..right]
23                    # dp[left][k] is the best we can do when left and k become last two balloons
24                    # [B1, B2, B3, B4] , left = 0, right = 3, k= 1 or 2
25                    # We are comparing popping B2 last resulting in [B1, B2, B4] or B3 last for [B1,B3,B4]
26                    # We have previously calculated the best cases for [B2, B4] and [B1, B3]
27                    total = gain + dp[left][k] + dp[k][right]
28                    if total > best:
29                        best = total
30                dp[left][right] = best
31        
32        # 5. Our answer is bursting everything between the two virtual 1’s
33        return dp[0][n-1]