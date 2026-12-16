class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        maxStreak = 0
        currentStreak = 0
        for i in range(len(nums)):
            if nums[i] == 1:
                currentStreak += 1
                maxStreak = max(currentStreak, maxStreak)
            elif nums[i] == 0:
                currentStreak = 0
        return maxStreak
            
            