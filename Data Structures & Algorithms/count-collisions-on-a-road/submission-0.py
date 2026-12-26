class Solution:
    def countCollisions(self, directions: str) -> int:
        stack = []
        res = 0
        for d in directions:
            if d == "S":
                while stack and stack[-1] == "R":
                    res += 1
                    stack.pop()
                stack.append(d)
            elif d == "L":
                if stack and stack[-1] == "S":
                    res += 1
                if stack and stack[-1] == "R":
                    first = True
                    while stack and stack[-1] == "R":
                        if first: 
                            res += 2
                            first = False
                        else: res += 1
                        stack.pop()
                    stack.append("S")
            else:
                stack.append(d)
        return res

