class Solution:
    def maximum69Number(self, num: int) -> int:
        numstr = str(num)
        res = ""
        used = False
        for i, c in enumerate(numstr):
            if c == "6" and not used:
                res += "9"
                used = True
            else:
                res += c
        return int(res)
                
