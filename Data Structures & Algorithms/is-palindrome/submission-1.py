class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        s = "".join(char for char in s if char.isalnum())
        firstPointer = 0
        secondPointer = len(s) - 1
        while (firstPointer < secondPointer):
            if (s[firstPointer] != s[secondPointer]):
                return False
            firstPointer += 1
            secondPointer -= 1
        return True
        