# Last updated: 12/23/2026, 8:20:06 AM
1class Solution:
2    def maxRepeating(self, sequence: str, word: str) -> int:
3        n = len(sequence)
4        m = len(word)
5        dp = [0] * (n + 1)
6
7        # Iterate over the sequence, starting from the word's length
8        for i in range(m, n + 1):
9            # Check if the substring of length m starting from index i is equal to the word
10            if sequence[i-m:i] == word:
11                dp[i] = dp[i - m] + 1
12
13        # Return the maximum dp value, which represents the maximum number of times the word can be repeated
14        return max(dp)
15
16        