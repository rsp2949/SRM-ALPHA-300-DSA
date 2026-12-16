class Solution:
    def countNodes(self, head):
        if head is None:
            return 0
        count = 0
        current = head
        while True:
            count += 1
            current = current.next
            if current == head:
                break
        return count
