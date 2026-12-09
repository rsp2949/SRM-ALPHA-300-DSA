class Solution:
    def printBothWays(self, head):
        current = head
        tail = None
        forward = []
        while current:
            forward.append(current.data)
            tail = current
            current = current.next
        backward = []
        current = tail
        while current:
            backward.append(current.data)
            current = current.prev
        print("Forward:", *forward)
        print("Backward:", *backward)
