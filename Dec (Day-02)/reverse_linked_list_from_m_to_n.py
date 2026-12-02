class Solution:
    def reverseBetween(self, head, left, right):
        if head is None or left == right:
            return head
        dummy = ListNode(0)
        dummy.next = head
        previous = dummy
        for _ in range(left - 1):
            previous = previous.next
        current = previous.next
        for _ in range(right - left):
            next_node = current.next
            current.next = next_node.next
            next_node.next = previous.next
            previous.next = next_node
        return dummy.next
