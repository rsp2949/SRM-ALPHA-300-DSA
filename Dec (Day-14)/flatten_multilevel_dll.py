class Solution:
    def flatten(self, head):
        if head is None:
            return None
        self.flattenTail(head)
        return head
    def flattenTail(self, head):
        current = head
        tail = head
        while current:
            next_node = current.next
            if current.child:
                child_head = current.child
                child_tail = self.flattenTail(child_head)
                current.next = child_head
                child_head.prev = current
                current.child = None
                if next_node:
                    child_tail.next = next_node
                    next_node.prev = child_tail
                tail = child_tail
            else:
                tail = current
            current = next_node
        return tail
