class Solution:
    def isPalindrome(self, head):
        if head is None:
            return True
        left = head
        right = head
        while right.next:
            right = right.next
        while left != right and left.prev != right:
            if left.data != right.data:
                return False
            left = left.next
            right = right.prev
        return left.data == right.data if left == right else left.data == right.data
