class Solution:
    def isCircularSentence(self, sentence: str) -> bool:
        words = sentence.split(" ")
        n = len(words)
        for i in range(n):
            curWord = words[i]
            nextWord = words[(i + 1) % n]
            if curWord[-1] != nextWord[0]: return False
        return True
