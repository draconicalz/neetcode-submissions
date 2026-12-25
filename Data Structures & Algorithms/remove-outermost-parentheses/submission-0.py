class Solution:
    def removeOuterParentheses(self, s: str) -> str:
        res = ""

        opened = 0
        cur = ""
        for c in s:
            if c == "(":
                if opened > 0: res += "("
                opened += 1
            else:
                if opened > 1: res += ")"
                opened -= 1
        return res

