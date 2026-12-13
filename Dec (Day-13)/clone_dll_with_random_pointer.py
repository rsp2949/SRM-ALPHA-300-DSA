class Solution:
    def cloneDLL(self, head):
        if head is None:
            return None
        copies = {}
        current = head
        while current:
            copies[current] = Node(current.data)
            current = current.next
        current = head
        while current:
            clone = copies[current]
            if current.prev:
                clone.prev = copies[current.prev]
            if current.next:
                clone.next = copies[current.next]
            if current.random:
                clone.random = copies[current.random]
            current = current.next
        return copies[head]
