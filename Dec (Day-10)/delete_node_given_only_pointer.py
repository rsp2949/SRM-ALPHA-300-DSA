class Solution:
    def deleteNode(self, node):
        if node is None or node.next is None:
            return
        previous = node.prev
        next_node = node.next
        if previous:
            previous.next = next_node
        next_node.prev = previous
        node.prev = None
        node.next = None
