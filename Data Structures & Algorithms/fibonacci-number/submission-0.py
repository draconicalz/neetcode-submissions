class Solution:
    def fib(self, n: int) -> int:
        last1 = 0
        last2 = 1
        if n == 0: return last1
        if n == 1: return last2
        for _ in range(n-2):
            temp = last2
            last2 += last1
            last1 = temp
        return last2 + last1
                
            

        
