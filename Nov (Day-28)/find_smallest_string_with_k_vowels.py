class Solution:
    def smallestString(self, s: str, k: int) -> int:
        vowels = "aeiou"
        if k == 0:
            return 0
        def possible(length):
            count = 0
            for i in range(length):
                if s[i] in vowels:
                    count += 1
            if count >= k:
                return True
            for right in range(length, len(s)):
                if s[right] in vowels:
                    count += 1
                if s[right - length] in vowels:
                    count -= 1
                if count >= k:
                    return True
            return False
        left = 1
        right = len(s)
        answer = -1
        while left <= right:
            mid = (left + right) // 2
            if possible(mid):
                answer = mid
                right = mid - 1
            else:
                left = mid + 1
        return answer
