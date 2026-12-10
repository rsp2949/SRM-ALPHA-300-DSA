class Solution:
    def insertAtPosition(self, head, pos, data):
        if pos < 0:
            return head
        new_node = Node(data)
        if pos == 0:
            new_node.next = head
            if head:
                head.prev = new_node
            return new_node
        current = head
        index = 0
        while current and index < pos - 1:
            current = current.next
            index += 1
        if current is None:
            return head
        new_node.next = current.next
        new_node.prev = current
        if current.next:
            current.next.prev = new_node
        current.next = new_node
        return head
