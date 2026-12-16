class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        num = 1
        for i in range(len(digits)):
            num += digits[i] * 10**(len(digits) - i - 1)
        return [i for i in str(num)]