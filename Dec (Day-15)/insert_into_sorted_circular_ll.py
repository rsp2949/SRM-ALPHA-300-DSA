class Solution:
    def sortedInsert(self, head, data):
        new_node = Node(data)
        if head is None:
            new_node.next = new_node
            return new_node
        current = head
        while True:
            next_node = current.next
            if current.data <= data <= next_node.data:
                break
            if current.data > next_node.data:
                if data >= current.data or data <= next_node.data:
                    break
            current = next_node
            if current == head:
                break
        new_node.next = current.next
        current.next = new_node
        if data < head.data:
            head = new_node
        return head
