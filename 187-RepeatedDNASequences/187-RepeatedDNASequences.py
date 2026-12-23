# Last updated: 12/23/2026, 8:53:16 AM
1class Solution:
2    def findRepeatedDnaSequences(self, s: str) -> List[str]:
3        return [t for t,f in Counter(s[i:i+10] for i in range(len(s)-9)).items() if f>1]