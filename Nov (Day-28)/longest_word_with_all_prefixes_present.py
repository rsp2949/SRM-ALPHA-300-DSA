class Solution:
    def longestWord(self, words: list[str]) -> str:
        def merge_sort(arr):
            if len(arr) <= 1:
                return arr
            mid = len(arr) // 2
            left = merge_sort(arr[:mid])
            right = merge_sort(arr[mid:])
            result = []
            i = 0
            j = 0
            while i < len(left) and j < len(right):
                if left[i] <= right[j]:
                    result.append(left[i])
                    i += 1
                else:
                    result.append(right[j])
                    j += 1
            while i < len(left):
                result.append(left[i])
                i += 1
            while j < len(right):
                result.append(right[j])
                j += 1
            return result
        words = merge_sort(words)
        def binary_search(target):
            left = 0
            right = len(words) - 1
            while left <= right:
                mid = (left + right) // 2
                if words[mid] == target:
                    return True
                elif words[mid] < target:
                    left = mid + 1
                else:
                    right = mid - 1
            return False
        result = ""
        for word in words:
            valid = True
            for i in range(1, len(word) + 1):
                if not binary_search(word[:i]):
                    valid = False
                    break
            if valid and len(word) > len(result):
                result = word
        return result
