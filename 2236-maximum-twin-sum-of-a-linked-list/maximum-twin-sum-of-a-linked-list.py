# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: ListNode | None) -> int:
        slow = head
        fast = head
        n = 0
        s,maxm = 0,0
        l = []
        while(slow):
            n += 1
            l.append(slow.val)
            slow = slow.next
        slow = head
        for i in range(n//2):
            s = l[i] + l[n-i-1]
            maxm = max(maxm,s)
        return maxm
