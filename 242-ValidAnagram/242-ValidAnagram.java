// Last updated: 12/23/2026, 6:29:56 AM
1class Solution {
2    public boolean isAnagram(String s, String t) {
3
4        if(s.length() != t.length()){
5            return false;
6        }
7
8        HashMap<Character, Integer> map = new HashMap<>();
9
10        for(int i = 0; i < s.length(); i++){
11            map.put(s.charAt(i), map.getOrDefault(s.charAt(i), 0) + 1);
12        }
13
14        for(int i = 0; i < t.length(); i++){
15
16            char ch = t.charAt(i);
17
18            if(!map.containsKey(ch)){
19                return false;
20            }
21
22            map.put(ch, map.get(ch) - 1);
23
24            if(map.get(ch) == 0){
25                map.remove(ch);
26            }
27        }
28
29        return map.isEmpty();
30    }
31}