class Solution:
    def isPrefixOfWord(self, sentence: str, searchWord: str) -> int:
        word_index = 1
        i = 0
        while i < len(sentence):
            while i < len(sentence) and sentence[i] == ' ':
                i += 1
            start = i
            j = 0
            matched = True
            while i < len(sentence) and sentence[i] != ' ':
                if j < len(searchWord):
                    if sentence[i] != searchWord[j]:
                        matched = False
                    j += 1
                else:
                    matched = False
                i += 1
            if matched and j >= len(searchWord):
                return word_index
            word_index += 1
        return -1
