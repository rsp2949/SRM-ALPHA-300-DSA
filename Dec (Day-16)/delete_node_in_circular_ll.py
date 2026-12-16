class Solution:
    def deleteNode(self, head, key):
        if head is None:
            return None
        current = head
        previous = None
        while True:
            if current.data == key:
                break
            previous = current
            current = current.next
            if current == head:
                return head
        if current.next == current:
            return None
        if current == head:
            tail = head
            while tail.next != head:
                tail = tail.next
            head = head.next
            tail.next = head
        else:
            previous.next = current.next
        current.next = None
        return head
