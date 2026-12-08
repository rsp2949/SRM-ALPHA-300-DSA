class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None
class Solution:
    def insertAtTail(self, head, x):
        new_node = Node(x)
        if head is None:
            return new_node
        current = head
        while current.next:
            current = current.next
        current.next = new_node
        new_node.prev = current
        return head
