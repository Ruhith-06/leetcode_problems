# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def oddEvenList(self, head: ListNode | None) -> ListNode | None:
        odd = ListNode(0)
        even = ListNode(0)

        o = odd
        e = even
        l = 0
        temp = head

        while(temp):
            l += 1
            temp = temp.next
        
        temp = head
        for i in range(1,l+1):
            if i%2 != 0:
                o.next = temp
                o = o.next
            else:
                e.next = temp
                e = e.next
            temp = temp.next
        o.next = even.next
        e.next = None
        return odd.next