class Solution:
    def countLetters(self, s: str) -> int:
        count = 0
        current = 0
        previous = ""
        for char in s:
            if char == previous:
                current += 1
            else:
                current = 1
                previous = char
            count += current
        return count
