# Last updated: 12/22/2026, 11:11:44 AM
1# Definition for singly-linked list.
2# class ListNode:
3#     def __init__(self, val=0, next=None):
4#         self.val = val
5#         self.next = next
6class Solution:
7    def reverseList(self, head: ListNode | None) -> ListNode | None:
8        c = head
9        p = None
10        while c:
11            t = c.next
12            c.next = p
13            p = c
14            c = t
15        return p