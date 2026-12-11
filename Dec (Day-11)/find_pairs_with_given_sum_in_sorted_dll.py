class Solution:
    def findPairsWithGivenSum(self, target, head):
        if head is None:
            return []
        left = head
        right = head
        while right.next:
            right = right.next
        result = []
        while left != right and left.prev != right:
            total = left.data + right.data
            if total == target:
                result.append((left.data, right.data))
                left = left.next
                right = right.prev
            elif total < target:
                left = left.next
            else:
                right = right.prev
        return result
