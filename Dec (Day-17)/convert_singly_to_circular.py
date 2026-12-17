class Solution:
    def circular(self, head):
        if head is None:
            return None
        current = head
        while current.next:
            current = current.next
        current.next = head
        return head
