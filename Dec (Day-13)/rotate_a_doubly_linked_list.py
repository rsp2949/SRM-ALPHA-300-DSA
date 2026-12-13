class Solution:
    def rotateDLL(self, head, k):
        if head is None or head.next is None or k == 0:
            return head
        tail = head
        length = 1
        while tail.next:
            tail = tail.next
            length += 1
        k = k % length
        if k == 0:
            return head
        tail.next = head
        head.prev = tail
        steps = length - k
        new_tail = head
        for _ in range(steps - 1):
            new_tail = new_tail.next
        new_head = new_tail.next
        new_tail.next = None
        new_head.prev = None
        return new_head
