class Solution:
    def makeSingly(self, head):
        if head is None:
            return None
        current = head
        while current.next != head:
            current = current.next
        current.next = None
        return head
