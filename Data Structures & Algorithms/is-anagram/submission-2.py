class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sList = []
        tList = []
        for i in range(len(s)):
            sList.append(s[i])
        for j in range(len(t)):
            tList.append(t[j])
        sList.sort()
        tList.sort()
        if (sList == tList):
            return True
        else:
            return False

        