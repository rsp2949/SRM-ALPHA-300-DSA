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
    def addOne(self, head):
        head = self.reverse(head)
        current = head
        carry = 1
        previous = None
        while current and carry:
            total = current.data + carry
            current.data = total % 10
            carry = total // 10
            previous = current
            current = current.next
        if carry:
            previous.next = Node(carry)
        return self.reverse(head)
