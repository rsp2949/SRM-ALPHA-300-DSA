class Solution:
    def reverseDLL(self, head):
        current = head
        new_head = None
        while current:
            current.prev, current.next = current.next, current.prev
            new_head = current
            current = current.prev
        return new_head
