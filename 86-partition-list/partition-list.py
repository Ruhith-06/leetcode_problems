# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def partition(self, head: ListNode | None, x: int) -> ListNode | None:
        # Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

        small = ListNode(0)
        large = ListNode(0)
        s = small
        l = large
        if head is None:
            return None
        temp=head
        while temp is not None:
            if temp.val<x:
                s.next=temp
                s=s.next
            else:
                l.next=temp
                l=l.next
            temp=temp.next
        s.next=large.next
        l.next=None
        return small.next