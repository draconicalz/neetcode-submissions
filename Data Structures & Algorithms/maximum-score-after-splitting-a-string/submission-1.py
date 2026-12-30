class Solution:
    def maxScore(self, s: str) -> int:
        curScore = 0
        for c in s:
            if c == "1": curScore += 1
        
        res = 0
        for i in range(len(s) - 1):
            if s[i] == "0": curScore += 1
            else: curScore -= 1
            res = max(res, curScore)
        return res
            


        