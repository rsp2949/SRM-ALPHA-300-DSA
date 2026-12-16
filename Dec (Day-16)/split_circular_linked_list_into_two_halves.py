class Solution:
    def splitList(self, head):
        if head is None:
            return None, None
        if head.next == head:
            return head, None
        slow = head
        fast = head
        while fast.next != head and fast.next.next != head:
            slow = slow.next
            fast = fast.next.next
        if fast.next.next == head:
            fast = fast.next
        second_head = slow.next
        slow.next = head
        fast.next = second_head
        return head, second_head
