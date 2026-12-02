class Solution:
    def reverseList(self, head):
        previous = None
        current = head
        while current:
            next_node = current.next
            current.next = previous
            previous = current
            current = next_node
        result = []
        current = previous
        while current:
            result.append(current.data)
            current = current.next
        return result
