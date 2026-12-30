class Solution:
    def isPathCrossing(self, path: str) -> bool:
        cur = [0, 0]
        seen = set()
        seen.add((cur[0], cur[1]))
        for d in path:
            if d == "N":
                cur[1] += 1
            if d == "S":
                cur[1] -= 1
            if d == "E":
                cur[0] -= 1
            if d == "W":
                cur[0] += 1
            if (cur[0], cur[1]) in seen: return True
            seen.add((cur[0], cur[1]))
        return False