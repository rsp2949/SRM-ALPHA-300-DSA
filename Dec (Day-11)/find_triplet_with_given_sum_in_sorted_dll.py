class Solution:
    def findTriplets(self, head, target):
        result = []
        first = head
        while first:
            left = first.next
            right = head
            while right and right.next:
                right = right.next
            while left and right and left != right and left.prev != right:
                total = first.data + left.data + right.data
                if total == target:
                    result.append(
                        (first.data, left.data, right.data)
                    )
                    left = left.next
                    right = right.prev
                elif total < target:
                    left = left.next
                else:
                    right = right.prev
            first = first.next
        return result
