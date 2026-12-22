# Last updated: 12/22/2026, 11:30:55 AM
1class Solution:
2    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]: 
3        if not lists or len(lists) == 0:
4            return None
5        
6        while len(lists) > 1:
7            temp = []
8            for i in range(0, len(lists), 2):
9                l1 = lists[i]
10                l2 = lists[i+1] if i + 1 < len(lists) else None
11                temp.append(self.merge_lists(l1, l2))
12            lists = temp
13        
14        return lists[0]
15    
16    def merge_lists(self, l1, l2):
17        node = ListNode()
18        ans = node
19        
20        while l1 and l2:
21            if l1.val > l2.val:
22                node.next = l2
23                l2 = l2.next
24            else:
25                node.next = l1
26                l1 = l1.next
27            node = node.next
28        
29        if l1:
30            node.next = l1
31        else:
32            node.next = l2
33        
34        return ans.next