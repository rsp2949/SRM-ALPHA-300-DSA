class Solution:
    def deleteNode(self, head, n):
        if head is None or n <= 0:
            return head
        fast = head
        for _ in range(n):
            if fast is None:
                return head
            fast = fast.next
        if fast is None:
            head = head.next
            if head:
                head.prev = None
            return head
        slow = head
        while fast.next:
            fast = fast.next
            slow = slow.next
        target = slow.next
        slow.next = target.next
        if target.next:
            target.next.prev = slow
        return head
