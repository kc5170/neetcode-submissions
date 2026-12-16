def sumOfSquares(n):
        digits = [int(d) for d in str(n)]
        sum = 0
        for i in range(len(digits)):
            sum += digits[i]**2
        return sum
        
class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()
        while n != 1:
            n = sumOfSquares(n)
            if n in seen:
                return False
            seen.add(n)
        
        return True

