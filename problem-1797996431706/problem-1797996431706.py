# Last updated: 12/23/2026, 8:57:11 AM
1class Solution:
2    def minValidStrings(self, words: List[str], target: str) -> int:
3        trie = {}
4        for word in words: 
5            node = trie
6            for ch in word: 
7                node = node.setdefault(ch, {})
8            node["#"] = word 
9        n = len(target) 
10        dp = [inf]*(n+1)
11        dp[n] = 0 
12        for i in range(n-1, -1, -1):
13            node = trie
14            for j in range(i, n):
15                if target[j] in node: node = node[target[j]]
16                else: break 
17                dp[i] = min(dp[i], 1 + dp[j+1])
18        return dp[0] if dp[0] < inf else -1 