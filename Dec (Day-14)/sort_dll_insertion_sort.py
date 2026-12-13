class Solution:
    def insertionSort(self, head):
        if head is None or head.next is None:
            return head
        sorted_head = head
        current = head.next
        sorted_head.next = None
        current.prev = None
        while current:
            next_node = current.next
            if current.data < sorted_head.data:
                current.next = sorted_head
                sorted_head.prev = current
                current.prev = None
                sorted_head = current
            else:
                position = sorted_head
                while position.next and position.next.data <= current.data:
                    position = position.next
                current.next = position.next
                current.prev = position
                if position.next:
                    position.next.prev = current
                position.next = current
            current = next_node
        return sorted_head
