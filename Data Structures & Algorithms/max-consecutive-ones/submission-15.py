class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        streakActive = False
        overallMax = 0
        for i in range(len(nums)):
            if nums[i] == 1 and not streakActive:
                streakActive = True
                currentMax = 1
            elif nums[i] == 1 and streakActive:
                currentMax += 1
            elif nums[i] == 0:
                streakActive = False
                currentMax = 0
            overallMax = max(overallMax, currentMax)
        return overallMax
            