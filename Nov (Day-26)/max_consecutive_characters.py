class Solution:
    def maxPower(self, s: str) -> int:
        max_count = 0
        current = 0
        previous = ""
        for char in s:
            if char == previous:
                current += 1
            else:
                current = 1
                previous = char
            if current > max_count:
                max_count = current
        return max_count
