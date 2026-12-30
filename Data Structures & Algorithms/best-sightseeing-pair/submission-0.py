class Solution:
    def maxScoreSightseeingPair(self, values: List[int]) -> int:
        curMax = 0
        res = 0
        for i in range(1, len(values)):
            curMax -= 1
            curMax = max(curMax, values[i - 1] - 1)
            res = max(res, curMax + values[i])
        return res
