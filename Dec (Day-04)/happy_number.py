class Solution:
    def squareSum(self, n):
        total = 0
        while n > 0:
            digit = n % 10
            total += digit * digit
            n //= 10
        return total
    def isHappy(self, n):
        slow = n
        fast = n
        while True:
            slow = self.squareSum(slow)
            fast = self.squareSum(self.squareSum(fast))
            if fast == 1 or slow == 1:
                return True
            if slow == fast:
                return False
