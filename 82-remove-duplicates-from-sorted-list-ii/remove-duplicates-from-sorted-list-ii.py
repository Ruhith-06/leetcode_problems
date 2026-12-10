# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        
        if head is None:
            return None
        if head.next is None:
            return head

        dummy = ListNode(0)
        dummy.next = head

        prev = dummy
        temp = head

        while(temp):
            if temp.next and temp.val == temp.next.val:
                while(temp.next and temp.val == temp.next.val):
                    temp = temp.next
                temp = temp.next
                prev.next = temp
                
            else:
                prev = temp
                temp = temp.next
            
        return dummy.next
