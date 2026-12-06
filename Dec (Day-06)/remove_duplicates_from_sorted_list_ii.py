class Solution:
    def deleteDuplicates(self, head):
        dummy = ListNode(0)
        dummy.next = head
        previous = dummy
        current = head
        while current:
            if current.next and current.val == current.next.val:
                duplicate_value = current.val
                while current and current.val == duplicate_value:
                    current = current.next
                previous.next = current
            else:
                previous = current
                current = current.next
        return dummy.next
