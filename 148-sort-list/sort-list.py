
class Solution:
    def sortList(self, head: ListNode | None) -> ListNode | None:
        if head is None or head.next is None:
            return head

        # Count nodes
        l = 0
        temp = head

        while temp:
            l += 1
            temp = temp.next

        # Split into two halves
        slow = head
        fast = head
        prev = None

        while fast and fast.next:
            prev = slow
            slow = slow.next
            fast = fast.next.next

        prev.next = None

        left = self.sortList(head)
        right = self.sortList(slow)

        # Merge sorted lists
        dummy = ListNode(0)
        temp = dummy

        while left and right:
            if left.val < right.val:
                temp.next = left
                left = left.next
            else:
                temp.next = right
                right = right.next

            temp = temp.next

        temp.next = left if left else right

        return dummy.next
