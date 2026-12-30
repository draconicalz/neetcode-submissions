class Solution:
    def maxScore(self, cardPoints: List[int], k: int) -> int:
        prefix = []
        suffix = []
        
        maxScore = sum(cardPoints)
        curScore = 0
        l = 0
        res = 0

        for r in range(len(cardPoints)):
            curScore += cardPoints[r]
            if r - l + 1 > len(cardPoints) - k: 
                curScore -= cardPoints[l]
                l += 1
            if r - l + 1 == len(cardPoints) - k:
                res = max(res, maxScore - curScore)
        return res