class Solution:
    def split(self, head):
        slow = head
        fast = head
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        second = slow.next
        slow.next = None
        if second:
            second.prev = None
        return second
    def merge(self, first, second):
        dummy = Node(0)
        tail = dummy
        while first and second:
            if first.data <= second.data:
                chosen = first
                first = first.next
            else:
                chosen = second
                second = second.next
            tail.next = chosen
            chosen.prev = tail
            tail = chosen
        remaining = first if first else second
        while remaining:
            chosen = remaining
            remaining = remaining.next
            tail.next = chosen
            chosen.prev = tail
            tail = chosen
        result = dummy.next
        result.prev = None
        return result
    def sortDoubly(self, head):
        if head is None or head.next is None:
            return head
        second = self.split(head)
        first_sorted = self.sortDoubly(head)
        second_sorted = self.sortDoubly(second)
        return self.merge(first_sorted, second_sorted)
