class Solution:
    def reverse(self, head):
        previous = None
        current = head
        while current:
            next_node = current.next
            current.next = previous
            previous = current
            current = next_node
        return previous
    def isPalindrome(self, head):
        if head is None or head.next is None:
            return True
        slow = head
        fast = head
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        second_half = self.reverse(slow.next)
        first = head
        second = second_half
        result = True
        while second:
            if first.val != second.val:
                result = False
                break
            first = first.next
            second = second.next
        slow.next = self.reverse(second_half)
        return result
