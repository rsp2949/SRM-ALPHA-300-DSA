class Solution:
    def deleteAtPosition(self, head, pos):
        if head is None or pos < 0:
            return head
        current = head
        index = 0
        while current and index < pos:
            current = current.next
            index += 1
        if current is None:
            return head
        if current.prev:
            current.prev.next = current.next
        else:
            head = current.next
        if current.next:
            current.next.prev = current.prev
        current.prev = None
        current.next = None
        return head
