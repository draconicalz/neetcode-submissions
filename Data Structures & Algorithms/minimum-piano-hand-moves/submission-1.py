class Solution:
    def minMoves(self, notes: List[int]) -> int:
        curMin = notes[0]
        curMax = notes[0]
        res = 0
        for i in range(1, len(notes)):
            curMin = min(curMin, notes[i])
            curMax = max(curMax, notes[i])
            if curMax - curMin + 1 > 5:
                curMax = notes[i]
                curMin = notes[i]
                res += 1
        return res





