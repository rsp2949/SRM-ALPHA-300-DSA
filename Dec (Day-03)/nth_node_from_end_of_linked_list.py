class Solution:
    def getKthFromLast(self, head, k):
        fast = head
        slow = head
        for _ in range(k):
            if fast is None:
                return -1
            fast = fast.next
        while fast:
            slow = slow.next
            fast = fast.next
        if slow is None:
            return -1
        return slow.data
