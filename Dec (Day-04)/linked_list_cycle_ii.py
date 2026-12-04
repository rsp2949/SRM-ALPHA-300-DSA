class Solution:
    def detectCycle(self, head):
        slow = head
        fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                first = head
                second = slow
                while first != second:
                    first = first.next
                    second = second.next
                return first
        return None
