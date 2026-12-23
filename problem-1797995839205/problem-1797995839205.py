# Last updated: 12/23/2026, 8:47:19 AM
1
2#Python Solution
3class Solution:
4    def stringMatching(self, words: List[str]) -> List[str]:
5        final_list = []
6        mega_word = " ".join(words)
7        for word in words:
8            if mega_word.count(word)>1:
9                final_list.append(word)
10        
11        return final_list