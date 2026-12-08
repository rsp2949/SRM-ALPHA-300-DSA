class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None
class Solution:
    def insertAtHead(self, head, x):
        new_node = Node(x)
        if head is None:
            return new_node
        new_node.next = head
        head.prev = new_node
        return new_node
