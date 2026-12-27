class Solution:
    def canSeePersonsCount(self, heights: List[int]) -> List[int]:
        res = [0] * len(heights)

        stack = []
        for i in range(len(heights)):
            height = heights[i]
            popped = []

            while stack and heights[stack[-1]] < height:
                idx = stack.pop()
                res[idx] += 1
                
            if stack:
                res[stack[-1]] += 1
            stack.append(i)

        return res