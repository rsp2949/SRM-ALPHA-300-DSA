class Solution:
    def reverseDLL(self, head, k):
        if head is None or k <= 1:
            return head
        current = head
        new_head = None
        previous_group_tail = None
        while current:
            group_start = current
            count = 0
            while current and count < k:
                current = current.next
                count += 1
            next_group = current
            node = group_start
            while node != next_group:
                next_node = node.next
                node.next = node.prev
                node.prev = next_node
                node = next_node
            group_start.prev = None
            group_start.next = next_group
            if next_group:
                next_group.prev = group_start
            if previous_group_tail:
                previous_group_tail.next = node
                node.prev = previous_group_tail
            else:
                new_head = node
            previous_group_tail = group_start
        return new_head
