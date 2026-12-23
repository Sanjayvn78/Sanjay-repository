# Last updated: 12/23/2026, 9:01:40 AM
1class Solution:
2    def beautifulIndices(self, s: str, a: str, b: str, k: int) -> List[int]:
3        # List to store the beautiful indices
4        ans = []
5        # Lists to store starting indices of occurrences of strings 'a' and 'b'
6        indices_a, indices_b = [], []
7        
8        # Step 2: Find indices of occurrences of string 'a'
9        for i in range(len(s) - len(a) + 1):
10            if s[i:i+len(a)] == a:
11                indices_a.append(i)
12        
13        # Step 3: Find indices of occurrences of string 'b'
14        for j in range(len(s) - len(b) + 1):
15            if s[j:j+len(b)] == b:
16                indices_b.append(j)
17        
18        # Step 4: Check conditions and add beautiful indices to 'ans'
19        for i in indices_a:
20            for j in indices_b:
21                # Check if substrings match and absolute difference <= k
22                if abs(i - j) <= k:
23                    ans.append(i)
24                    break
25        
26        # Step 5: Sort the beautiful indices in ascending order
27        ans.sort()
28        
29        # Step 6: Return the final result
30        return ans
31